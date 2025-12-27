# 📊 Sentiment Analysis on ChatGPT Tweets

## 📌 Project Overview

This project performs **sentiment analysis** on tweets containing the hashtag **#ChatGPT** to understand public opinion toward the ChatGPT language model.
The analysis helps identify whether the overall sentiment is **Positive**, **Negative**, or **Neutral** using **Natural Language Processing (NLP)** techniques.

The dataset was scraped from **X (Twitter)** and contains real user-generated content, making this a realistic and business-relevant analytics project.

---

## 🎯 Business Objective

An AI company wants to perform **competitor research** on ChatGPT by analyzing:

* Public sentiment trends
* Engagement patterns (likes, retweets)
* Overall perception of the ChatGPT product

---

## 🧠 What is Sentiment Analysis?

Sentiment analysis is a branch of NLP that identifies the emotional tone of text data.
In this project, tweets are classified into:

* **Positive**
* **Negative**
* **Neutral**

This helps organizations:

* Track brand reputation
* Understand customer perception
* Support marketing and product decisions

---

## 🗂 Dataset Description

**File:** `chatgpt1.csv`

Each row represents a tweet with the hashtag **#ChatGPT**.

### Key Columns Used

* `Text` – Tweet content (main input)
* `Language` – Used to filter English tweets
* `Datetime` – Timestamp of tweet
* `LikeCount` – Engagement metric
* `RetweetCount` – Engagement metric

> ⚠️ Note: Only **English tweets** are analyzed since the sentiment model performs best on English text.

---

## 🛠 Tools & Technologies

* **Python**
* **Pandas** – Data manipulation
* **NLTK** – Stopword removal
* **TextBlob** – Sentiment scoring
* **Matplotlib** – Data visualization
* **Logging** – Pipeline tracking

---

## 📁 Project Structure

```
sentiment-analysis-chatgpt/
│
├── data/
│   ├── raw/
│   │   └── chatgpt1.csv
│   └── processed/
│       └── sentiment_results.csv
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── logger.py
│   ├── data_cleaning.py
│   ├── sentiment_model.py
│   └── visualization.py
│
├── outputs/
│   └── figures/
│       ├── sentiment_distribution.png
│       └── engagement_by_sentiment.png
│
├── logs/
│   └── sentiment_pipeline.log
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 🔄 Project Workflow

1. Load raw tweet data
2. Filter English tweets
3. Clean text (remove URLs, mentions, stopwords, symbols)
4. Apply sentiment analysis using **TextBlob**
5. Classify sentiment based on polarity score
6. Save processed results
7. Generate visualizations
8. Log pipeline execution

---

## 📊 Output & Visualizations

* **Sentiment Distribution** (Positive / Neutral / Negative)
* **Average Likes by Sentiment**
* Cleaned dataset with sentiment labels saved as CSV

---

## ▶️ How to Run the Project

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 2️⃣ Download NLTK Stopwords

```bash
python -m nltk.downloader stopwords
```

### 3️⃣ Run the Pipeline

```bash
python main.py
```

---

## 📈 Results & Insights

* Majority of tweets show **positive sentiment** toward ChatGPT
* Positive tweets receive **higher average engagement**
* Neutral tweets often contain factual or informational content

---

## ⚠️ Limitations

* TextBlob uses a **rule-based approach**
* Sarcasm and emojis may not always be interpreted correctly
* Only English tweets are included

---

## 🚀 Future Enhancements

* Emoji-based sentiment scoring
* Multilingual sentiment models
* Word clouds for positive & negative tweets
* Dashboard integration (Power BI / Tableau)

---

## 👤 Author

**Prasanta Kumar Deb**
Data Analyst

---

## 📌 Key Takeaway

This project demonstrates an **end-to-end NLP pipeline**, including data cleaning, sentiment modeling, visualization, and logging—designed using **industry-standard Python project structure**.
