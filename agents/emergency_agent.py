import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader


# ==========================================
# EMERGENCY MODEL
# ==========================================

class EmergencyModel(nn.Module):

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
# EMERGENCY AGENT
# ==========================================

class EmergencyAgent:

    def __init__(self):

        self.model = EmergencyModel()

        self.is_trained = False

        self.mean = None
        self.std = None


    # ==========================================
    # LOAD DATA
    # ==========================================

    def load_data(self):

        data = pd.read_csv(
            "data/emergency.csv"
        )

        return data


    # ==========================================
    # PREPARE DATA
    # ==========================================

    def prepare_data(self, data):

        features = [
            "accident_severity",
            "people_involved",
            "traffic_level",
            "weather_risk"
        ]

        target = "emergency_priority"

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

        split_index = int(
            len(X) * 0.8
        )

        X_train = X[:split_index]
        X_test = X[split_index:]

        y_train = y[:split_index]
        y_test = y[split_index:]


        # ======================================
        # NORMALIZATION
        # ======================================

        self.mean = X_train.mean(
            axis=0
        )

        self.std = X_train.std(
            axis=0
        )

        self.std[
            self.std == 0
        ] = 1

        X_train = (
            X_train - self.mean
        ) / self.std

        X_test = (
            X_test - self.mean
        ) / self.std


        # ======================================
        # PYTORCH TENSORS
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

        print(
            "Training Emergency Agent..."
        )

        epochs = 20

        self.model.train()

        for epoch in range(epochs):

            total_loss = 0

            for batch_X, batch_y in loader:

                optimizer.zero_grad()

                output = self.model(
                    batch_X
                )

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

        self.model.eval()

        with torch.no_grad():

            output = self.model(
                X_test
            )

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

        print(
            "Emergency Agent training completed."
        )

        print(
            f"Emergency Agent accuracy: "
            f"{accuracy:.4f}"
        )

        return accuracy


    # ==========================================
    # PREDICT EMERGENCY PRIORITY
    # ==========================================

    def predict(
        self,
        accident_severity,
        people_involved,
        traffic_level,
        weather_risk
    ):

        if not self.is_trained:

            raise RuntimeError(
                "Emergency Agent must be trained "
                "before prediction."
            )


        # ======================================
        # PREPARE INPUT
        # ======================================

        input_data = np.array(
            [[
                accident_severity,
                people_involved,
                traffic_level,
                weather_risk
            ]],
            dtype=np.float32
        )


        # ======================================
        # SAME NORMALIZATION AS TRAINING
        # ======================================

        input_data = (
            input_data - self.mean
        ) / self.std


        # ======================================
        # PYTORCH TENSOR
        # ======================================

        input_tensor = torch.tensor(
            input_data,
            dtype=torch.float32
        )


        # ======================================
        # MODEL PREDICTION
        # ======================================

        self.model.eval()

        with torch.no_grad():

            output = self.model(
                input_tensor
            )


            # Convert logits to probabilities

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


        # ======================================
        # LABELS
        # ======================================

        labels = [
            "LOW",
            "MEDIUM",
            "HIGH"
        ]


        # ======================================
        # RETURN RESULT
        # ======================================

        return {
            "label": labels[prediction],
            "confidence": round(
                confidence * 100,
                2
            )
        }


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    print(
        "======================================"
    )

    print(
        "EMERGENCY AI AGENT"
    )

    print(
        "======================================"
    )


    # ======================================
    # CREATE AGENT
    # ======================================

    agent = EmergencyAgent()


    # ======================================
    # TRAIN
    # ======================================

    accuracy = agent.train()


    print()

    print(
        "Testing Emergency Agent..."
    )


    # ======================================
    # TEST INPUT
    # ======================================

    result = agent.predict(
        accident_severity=2,
        people_involved=10,
        traffic_level=2,
        weather_risk=2
    )


    # ======================================
    # DISPLAY INPUT
    # ======================================

    print()

    print(
        "Test Input:"
    )

    print(
        "Accident Severity: 2"
    )

    print(
        "People Involved: 10"
    )

    print(
        "Traffic Level: 2"
    )

    print(
        "Weather Risk: 2"
    )


    # ======================================
    # DISPLAY RESULT
    # ======================================

    print()

    print(
        "Predicted Emergency Priority:",
        result
    )


    print()

    print(
        "======================================"
    )

    print(
        "Emergency Agent finished successfully."
    )

    print(
        "======================================"
    )