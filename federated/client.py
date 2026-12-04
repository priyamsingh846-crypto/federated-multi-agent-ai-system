import sys
import os

import flwr as fl
import pandas as pd
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from models.federated_model import FederatedModel
from federated.config import (
    SERVER_ADDRESS,
    LOCAL_EPOCHS,
    BATCH_SIZE
)


class FederatedClient(fl.client.NumPyClient):

    def __init__(self, client_id):

        self.client_id = client_id

        self.model = FederatedModel(
            input_size=4,
            output_size=3
        )

        self.criterion = nn.CrossEntropyLoss()

        (
            self.X_train,
            self.y_train,
            self.X_test,
            self.y_test
        ) = self.load_data()

    def load_data(self):

        data = pd.read_csv("data/traffic.csv")

        X = data[
            [
                "traffic_density",
                "average_speed",
                "accident",
                "road_condition"
            ]
        ].values

        y = data["congestion_level"].values

        X = torch.tensor(
            X,
            dtype=torch.float32
        )

        y = torch.tensor(
            y,
            dtype=torch.long
        )

        split_index = int(len(X) * 0.8)

        X_train = X[:split_index]
        y_train = y[:split_index]

        X_test = X[split_index:]
        y_test = y[split_index:]

        return (
            X_train,
            y_train,
            X_test,
            y_test
        )

    def get_parameters(self, config):

        return [
            parameter.detach().numpy()
            for parameter in self.model.parameters()
        ]

    def set_parameters(self, parameters):

        for parameter, new_parameter in zip(
            self.model.parameters(),
            parameters
        ):

            parameter.data = torch.tensor(
                new_parameter,
                dtype=torch.float32
            )

    def fit(self, parameters, config):

        print()
        print("======================================")
        print(
            f"CLIENT {self.client_id} LOCAL TRAINING"
        )
        print("======================================")

        self.set_parameters(parameters)

        dataset = TensorDataset(
            self.X_train,
            self.y_train
        )

        dataloader = DataLoader(
            dataset,
            batch_size=BATCH_SIZE,
            shuffle=True
        )

        optimizer = torch.optim.Adam(
            self.model.parameters(),
            lr=0.001
        )

        self.model.train()

        for epoch in range(LOCAL_EPOCHS):

            total_loss = 0.0

            for X_batch, y_batch in dataloader:

                optimizer.zero_grad()

                outputs = self.model(X_batch)

                loss = self.criterion(
                    outputs,
                    y_batch
                )

                loss.backward()

                optimizer.step()

                total_loss += loss.item()

            print(
                f"Epoch {epoch + 1}/{LOCAL_EPOCHS} "
                f"- Loss: {total_loss:.4f}"
            )

        print(
            f"Client {self.client_id} "
            f"training completed."
        )

        self.model.eval()

        with torch.no_grad():

            outputs = self.model(
                self.X_train
            )

            predictions = torch.argmax(
                outputs,
                dim=1
            )

            training_accuracy = (
                (predictions == self.y_train)
                .float()
                .mean()
                .item()
            )

        print(
            f"Client {self.client_id} "
            f"training accuracy: "
            f"{training_accuracy:.4f}"
        )

        return (
            self.get_parameters(config),
            len(self.X_train),
            {
                "accuracy": training_accuracy
            }
        )

    def evaluate(self, parameters, config):

        self.set_parameters(parameters)

        self.model.eval()

        with torch.no_grad():

            outputs = self.model(
                self.X_test
            )

            loss = self.criterion(
                outputs,
                self.y_test
            )

            predictions = torch.argmax(
                outputs,
                dim=1
            )

            accuracy = (
                (predictions == self.y_test)
                .float()
                .mean()
                .item()
            )

        print(
            f"Client {self.client_id} "
            f"evaluation accuracy: "
            f"{accuracy:.4f}"
        )

        return (
            float(loss.item()),
            len(self.X_test),
            {
                "accuracy": accuracy
            }
        )


def start_client(client_id):

    print("======================================")
    print("FEDERATED LEARNING CLIENT")
    print("======================================")

    print()
    print("Client ID:", client_id)

    print(
        "Server address:",
        SERVER_ADDRESS
    )

    print()
    print("Connecting to Flower server...")

    fl.client.start_client(
        server_address=SERVER_ADDRESS,
        client=FederatedClient(
            client_id
        ).to_client(),
    )


if __name__ == "__main__":

    client_id = 1

    if len(sys.argv) > 1:

        client_id = int(
            sys.argv[1]
        )

    start_client(client_id)