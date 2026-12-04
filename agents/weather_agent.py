import pandas as pd
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader


# ==========================================
# WEATHER MODEL
# ==========================================

class WeatherModel(nn.Module):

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
# WEATHER AGENT
# ==========================================

class WeatherAgent:

    def __init__(self):

        self.model = WeatherModel()

        self.is_trained = False

        self.mean = None
        self.std = None


    # ==========================================
    # LOAD DATA
    # ==========================================

    def load_data(self):

        data = pd.read_csv("data/weather.csv")

        return data


    # ==========================================
    # PREPARE DATA
    # ==========================================

    def prepare_data(self, data):

        features = [
            "temperature",
            "humidity",
            "rainfall",
            "wind_speed"
        ]

        target = "weather_risk"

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

        print("Training Weather Agent...")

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

        print(
            "Weather Agent training completed."
        )

        print(
            f"Weather Agent accuracy: "
            f"{accuracy:.4f}"
        )

        return accuracy


    # ==========================================
    # PREDICT WEATHER RISK
    # ==========================================

    def predict(
        self,
        temperature,
        humidity,
        rainfall,
        wind_speed
    ):

        if not self.is_trained:

            raise RuntimeError(
                "Weather Agent must be trained "
                "before prediction."
            )

        input_data = [[
            temperature,
            humidity,
            rainfall,
            wind_speed
        ]]

        # ======================================
        # NORMALIZATION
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
            # Convert output into
# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    print("======================================")

    print("WEATHER AI AGENT")

    print("======================================")


    agent = WeatherAgent()

    accuracy = agent.train()


    print()

    print("Testing Weather Agent...")


    result = agent.predict(
        temperature=35,
        humidity=90,
        rainfall=85,
        wind_speed=45
    )


    print()

    print("Test Input:")

    print("Temperature: 35")

    print("Humidity: 90")

    print("Rainfall: 85")

    print("Wind Speed: 45")


    print()

    print(
        "Predicted Weather Risk:",
        result
    )


    print()

    print("======================================")

    print(
        "Weather Agent finished successfully."
    )

    print("======================================")