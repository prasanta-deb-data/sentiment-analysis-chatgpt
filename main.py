from src.data_cleaning import load_and_clean_data
from src.sentiment_model import apply_sentiment
from src.visualization import (
    plot_sentiment_distribution,
    plot_engagement_by_sentiment
)
from src.config import PROCESSED_DATA_PATH, FIGURES_PATH
from src.logger import logger


def main():
    logger.info("Sentiment analysis pipeline started")

    df = load_and_clean_data()
    df = apply_sentiment(df)

    df.to_csv(PROCESSED_DATA_PATH, index=False)
    logger.info("Processed data saved")

    plot_sentiment_distribution(
        df,
        FIGURES_PATH / "sentiment_distribution.png"
    )

    plot_engagement_by_sentiment(
        df,
        FIGURES_PATH / "engagement_by_sentiment.png"
    )

    logger.info("Pipeline completed successfully")
    print("✅ Sentiment analysis completed successfully!")


if __name__ == "__main__":
    main()
