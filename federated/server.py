
import os
import pandas as pd
import flwr as fl

from federated.config import (
    NUM_CLIENTS,
    NUM_ROUNDS,
    SERVER_ADDRESS
)

from federated.strategy import create_strategy


def start_server():

    print("======================================")
    print("FEDERATED LEARNING SERVER")
    print("======================================")

    print()
    print("Number of clients:", NUM_CLIENTS)
    print("Number of rounds:", NUM_ROUNDS)
    print("Server address:", SERVER_ADDRESS)

    print()
    print("Starting Flower server...")

    strategy = create_strategy()

    history = fl.server.start_server(
        server_address=SERVER_ADDRESS,
        config=fl.server.ServerConfig(
            num_rounds=NUM_ROUNDS
        ),
        strategy=strategy,
    )

    print()
    print("======================================")
    print("FEDERATED TRAINING RESULTS")
    print("======================================")

    # Training loss
    print()
    print("Training Loss:")

    for round_number, loss in history.losses_distributed:

        print(
            f"Round {round_number}: "
            f"{loss:.4f}"
        )

    # Training accuracy
    print()
    print("Training Accuracy:")

    training_accuracy = (
        history.metrics_distributed_fit.get(
            "accuracy",
            []
        )
    )

    for round_number, accuracy in training_accuracy:

        print(
            f"Round {round_number}: "
            f"{accuracy:.4f}"
        )

    # Evaluation accuracy
    print()
    print("Evaluation Accuracy:")

    evaluation_accuracy = (
        history.metrics_distributed.get(
            "accuracy",
            []
        )
    )

    for round_number, accuracy in evaluation_accuracy:

        print(
            f"Round {round_number}: "
            f"{accuracy:.4f}"
        )

    # Save results
    os.makedirs(
        "results",
        exist_ok=True
    )

    training_losses = dict(
        history.losses_distributed
    )

    training_accuracy_dict = dict(
        training_accuracy
    )

    evaluation_accuracy_dict = dict(
        evaluation_accuracy
    )

    results = []

    for round_number in range(
        1,
        NUM_ROUNDS + 1
    ):

        results.append({
            "round": round_number,
            "training_loss": training_losses.get(
                round_number
            ),
            "training_accuracy": training_accuracy_dict.get(
                round_number
            ),
            "evaluation_accuracy": evaluation_accuracy_dict.get(
                round_number
            )
        })

    results_df = pd.DataFrame(
        results
    )

    results_df.to_csv(
        "results/federated_results.csv",
        index=False
    )

    print()
    print(
        "Results saved to "
        "results/federated_results.csv"
    )

    print()
    print(
        "Federated training completed successfully."
    )

    print("======================================")


if __name__ == "__main__":

    start_server()
