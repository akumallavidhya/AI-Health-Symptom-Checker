import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def generate_visualizations():

    df = pd.read_csv("dataset.csv")

    plt.figure(figsize=(8, 5))

    disease_counts = df["Disease"].value_counts()

    disease_counts.plot(kind="bar")

    plt.title("Disease Distribution")
    plt.ylabel("Count")

    plt.tight_layout()

    plt.savefig("disease_distribution.png")

    plt.close()

    plt.figure(figsize=(8, 6))

    sns.heatmap(
        df.drop("Disease", axis=1).corr(),
        annot=True
    )

    plt.title("Symptom Correlation Heatmap")

    plt.tight_layout()

    plt.savefig("symptom_heatmap.png")

    plt.close()

    print("Charts generated successfully.")