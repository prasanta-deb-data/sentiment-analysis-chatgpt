import re
import pandas as pd
import nltk
from nltk.corpus import stopwords
from src.config import RAW_DATA_PATH
from src.logger import logger

# Download stopwords if not available
nltk.download("stopwords")

STOP_WORDS = set(stopwords.words("english"))


def clean_text(text: str) -> str:
    """
    Clean tweet text by removing noise and stopwords
    """
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)   # remove URLs
    text = re.sub(r"@\w+", "", text)             # remove mentions
    text = re.sub(r"#", "", text)                # remove hashtag symbol
    text = re.sub(r"[^a-z\s]", "", text)         # remove special chars
    text = " ".join(word for word in text.split() if word not in STOP_WORDS)
    return text


def load_and_clean_data() -> pd.DataFrame:
    """
    Load raw data and apply cleaning steps
    """
    logger.info("Loading raw dataset")

    df = pd.read_csv(RAW_DATA_PATH)

    logger.info(f"Initial dataset size: {df.shape}")

    # Keep English tweets only
    df = df[df["Language"] == "en"]

    # Drop empty tweets
    df = df.dropna(subset=["Text"])

    logger.info(f"After filtering English tweets: {df.shape}")

    # Clean text
    df["clean_text"] = df["Text"].apply(clean_text)

    logger.info("Text cleaning completed")

    return df
