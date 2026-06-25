import matplotlib.pyplot as plt
import matplotlib.pyplot as plt


def plot_correlation_heatmap(correlation_matrix):

    plt.figure("Correlation heatmap",figsize=(8, 6))

    plt.imshow(correlation_matrix)

    plt.colorbar()

    plt.xticks(
        range(len(correlation_matrix.columns)),
        correlation_matrix.columns,
        rotation=45
    )

    plt.yticks(
        range(len(correlation_matrix.columns)),
        correlation_matrix.columns
    )

    plt.tight_layout()

    plt.show()

def plot_portfolio_weights(weights):

    labels = list(weights.keys())

    values = list(weights.values())

    plt.figure("Optimal Portfolio Allocation",figsize=(8, 8))

    plt.pie(
        values,
        labels=labels,
        autopct="%1.1f%%"
    )

    plt.title("Optimal Portfolio Allocation")

    plt.show()