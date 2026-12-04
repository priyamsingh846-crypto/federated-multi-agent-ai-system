import flwr as fl

from federated.config import NUM_CLIENTS


def aggregate_fit_metrics(metrics):

    total_examples = sum(
        num_examples
        for num_examples, _ in metrics
    )

    weighted_accuracy = sum(
        num_examples * metric["accuracy"]
        for num_examples, metric in metrics
    )

    average_accuracy = weighted_accuracy / total_examples

    return {
        "accuracy": average_accuracy
    }


def aggregate_evaluate_metrics(metrics):

    total_examples = sum(
        num_examples
        for num_examples, _ in metrics
    )

    weighted_accuracy = sum(
        num_examples * metric["accuracy"]
        for num_examples, metric in metrics
    )

    average_accuracy = weighted_accuracy / total_examples

    return {
        "accuracy": average_accuracy
    }


def create_strategy():

    strategy = fl.server.strategy.FedAvg(
        fraction_fit=1.0,
        fraction_evaluate=1.0,
        min_fit_clients=NUM_CLIENTS,
        min_evaluate_clients=NUM_CLIENTS,
        min_available_clients=NUM_CLIENTS,

        fit_metrics_aggregation_fn=aggregate_fit_metrics,

        evaluate_metrics_aggregation_fn=aggregate_evaluate_metrics,
    )

    return strategy