from textblob import TextBlob
from src.config import POSITIVE_THRESHOLD, NEGATIVE_THRESHOLD
from src.logger import logger


def get_sentiment_polarity(text: str) -> float:
    """
    Return polarity score using TextBlob
    """
    return TextBlob(text).sentiment.polarity


def classify_sentiment(polarity: float) -> str:
    """
    Classify sentiment based on polarity score
    """
    if polarity > POSITIVE_THRESHOLD:
        return "Positive"
    elif polarity < NEGATIVE_THRESHOLD:
        return "Negative"
    else:
        return "Neutral"


def apply_sentiment(df):
    """
    Apply sentiment analysis on cleaned text
    """
    logger.info("Applying sentiment analysis")

    df["polarity"] = df["clean_text"].apply(get_sentiment_polarity)
    df["sentiment"] = df["polarity"].apply(classify_sentiment)

    logger.info("Sentiment classification completed")

    return df
