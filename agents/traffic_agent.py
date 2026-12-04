import pandas as pd
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader


# ==========================================
# TRAFFIC MODEL
# ==========================================

class TrafficModel(nn.Module):

    def __init__(self):
        super().__init__()

        self.network = nn.Sequential(
            nn.Linear(4, 16),
            nn.ReLU(),
            nn.Linear(16, 8),
            nn.ReLU(),
            nn.Linear(8, 3)
        )

    def forward(self, x):
        return self.network(x)


# ==========================================
# TRAFFIC AGENT
# ==========================================

class TrafficAgent:

    def __init__(self):

        self.model = TrafficModel()

        self.is_trained = False

        self.mean = None
        self.std = None

    # ==========================================
    # LOAD DATA
    # ==========================================

    def load_data(self):

        data = pd.read_csv("data/traffic.csv")

        return data

    # ==========================================
    # PREPARE DATA
    # ==========================================

    def prepare_data(self, data):

        features = [
            "traffic_density",
            "average_speed",
            "accident",
            "road_condition"
        ]

        target = "congestion_level"

        X = data[features].values
        y = data[target].values

        return X, y

    # ==========================================
    # TRAIN MODEL
    # ==========================================

    def train(self):

        data = self.load_data()

        X, y = self.prepare_data(data)

        # ======================================
        # TRAIN / TEST SPLIT
        # ======================================

        split_index = int(len(X) * 0.8)

        X_train = X[:split_index]
        X_test = X[split_index:]

        y_train = y[:split_index]
        y_test = y[split_index:]

        # ======================================
        # NORMALIZATION
        # ======================================

        self.mean = X_train.mean(axis=0)
        self.std = X_train.std(axis=0)

        self.std[self.std == 0] = 1

        X_train = (X_train - self.mean) / self.std
        X_test = (X_test - self.mean) / self.std

        # ======================================
        # CONVERT TO PYTORCH TENSORS
        # ======================================

        X_train = torch.tensor(
            X_train,
            dtype=torch.float32
        )

        y_train = torch.tensor(
            y_train,
            dtype=torch.long
        )

        X_test = torch.tensor(
            X_test,
            dtype=torch.float32
        )

        y_test = torch.tensor(
            y_test,
            dtype=torch.long
        )

        # ======================================
        # DATA LOADER
        # ======================================

        dataset = TensorDataset(
            X_train,
            y_train
        )

        loader = DataLoader(
            dataset,
            batch_size=32,
            shuffle=True
        )

        # ======================================
        # LOSS + OPTIMIZER
        # ======================================

        criterion = nn.CrossEntropyLoss()

        optimizer = torch.optim.Adam(
            self.model.parameters(),
            lr=0.001
        )

        # ======================================
        # LOCAL TRAINING
        # ======================================

        print("Training Traffic Agent...")

        epochs = 20

        for epoch in range(epochs):

            total_loss = 0

            for batch_X, batch_y in loader:

                optimizer.zero_grad()

                output = self.model(batch_X)

                loss = criterion(
                    output,
                    batch_y
                )

                loss.backward()

                optimizer.step()

                total_loss += loss.item()

            if (epoch + 1) % 5 == 0:

                print(
                    f"Epoch {epoch + 1}/{epochs} "
                    f"Loss: {total_loss:.4f}"
                )

        # ======================================
        # EVALUATION
        # ======================================

        with torch.no_grad():

            output = self.model(X_test)

            predictions = torch.argmax(
                output,
                dim=1
            )

            accuracy = (
                (predictions == y_test)
                .float()
                .mean()
                .item()
            )

        self.is_trained = True

        print("Traffic Agent training completed.")

        print(
            f"Traffic Agent accuracy: {accuracy:.4f}"
        )

        return accuracy

    # ==========================================
    # PREDICT CONGESTION
    # ==========================================

    def predict(
        self,
        traffic_density,
        average_speed,
        accident,
        road_condition
    ):

        if not self.is_trained:

            raise RuntimeError(
                "Traffic Agent must be trained before prediction."
            )

        input_data = [[
            traffic_density,
            average_speed,
            accident,
            road_condition
        ]]

        # ======================================
        # SAME NORMALIZATION AS TRAINING
        # ======================================

        input_data = (
            (input_data - self.mean)
            / self.std
        )

        input_tensor = torch.tensor(
            input_data,
            dtype=torch.float32
        )

        # ======================================
        # MODEL PREDICTION
        # ======================================

        with torch.no_grad():

            output = self.model(
                input_tensor
            )

            # Convert output into probabilities
            probabilities = torch.softmax(
                output,
                dim=1
            )

            # Get predicted class
            prediction = torch.argmax(
                probabilities,
                dim=1
            ).item()

            # Get confidence
            confidence = probabilities[
                0,
                prediction
            ].item()

        labels = {
            0: "LOW",
            1: "MEDIUM",
            2: "HIGH"
        }

        return {
            "label": labels[int(prediction)],
            "confidence": round(
                confidence * 100,
                2
            )
        }


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    print("======================================")

    print("TRAFFIC AI AGENT")

    print("======================================")

    agent = TrafficAgent()

    accuracy = agent.train()

    print()

    print("Testing Traffic Agent...")

    result = agent.predict(
        traffic_density=90,
        average_speed=15,
        accident=1,
        road_condition=2
    )

    print()

    print("Test Input:")

    print("Traffic Density: 90")

    print("Average Speed: 15")

    print("Accident: Yes")

    print("Road Condition: 2")

    print()

    print("Predicted Congestion:")

    print(result)

    print()

    print("======================================")

    print(
        "Traffic Agent finished successfully."
    )

    print("======================================")