from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data paths
RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "chatgpt1.csv"
PROCESSED_DATA_PATH = BASE_DIR / "data" / "processed" / "sentiment_results.csv"

# Output paths
FIGURES_PATH = BASE_DIR / "outputs" / "figures"
LOG_PATH = BASE_DIR / "logs" / "sentiment_pipeline.log"

# Sentiment thresholds
POSITIVE_THRESHOLD = 0.1
NEGATIVE_THRESHOLD = -0.1
