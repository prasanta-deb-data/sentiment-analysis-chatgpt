import matplotlib.pyplot as plt
from src.logger import logger


def plot_sentiment_distribution(df, output_path):
    logger.info("Creating sentiment distribution plot")

    sentiment_counts = df["sentiment"].value_counts()

    plt.figure(figsize=(8, 5))
    sentiment_counts.plot(kind="bar")
    plt.title("Sentiment Distribution of ChatGPT Tweets")
    plt.xlabel("Sentiment")
    plt.ylabel("Number of Tweets")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def plot_engagement_by_sentiment(df, output_path):
    logger.info("Creating engagement vs sentiment plot")

    engagement = df.groupby("sentiment")["LikeCount"].mean()

    plt.figure(figsize=(8, 5))
    engagement.plot(kind="bar")
    plt.title("Average Likes by Sentiment")
    plt.xlabel("Sentiment")
    plt.ylabel("Average Likes")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
