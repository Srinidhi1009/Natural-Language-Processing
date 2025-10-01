# Task 3: Natural Language Processing (NLP)

## 📌 Description
Perform sentiment analysis on text using **NLTK's VADER Sentiment Analyzer**.

---

## 📖 Overview
Natural Language Processing (NLP) helps computers understand, interpret, 
and analyze human language. One common NLP task is **sentiment analysis**, 
where text is classified as positive, negative, or neutral.  

In this task:
- The **VADER Sentiment Analyzer** from NLTK is used.  
- It calculates sentiment polarity scores for input text.  
- Sentiment is expressed as positive, neutral, negative, and compound values.  

---

## ⚙️ Steps Performed
1. Import and initialize **NLTK SentimentIntensityAnalyzer**.  
2. Provide a sample sentence for analysis.  
3. Compute sentiment polarity scores.  
4. Print sentiment results.  

---

## 📊 Expected Output

```
Sentiment: {'neg': 0.186, 'neu': 0.534, 'pos': 0.280, 'compound': 0.1531}
```

* **neg:** Negative sentiment
* **neu:** Neutral sentiment
* **pos:** Positive sentiment
* **compound:** Overall score (-1 = very negative, +1 = very positive)

---

## 🛠️ Requirements

Install the required library:

```bash
pip install nltk
```

Download the VADER lexicon:

```bash
python -m nltk.downloader vader_lexicon
```

---
## 🚀 How to Run

Run the script:

```bash
python task3_nlp.py
```
## 🔮 Future Enhancements

* Analyze multiple sentences or paragraphs.
* Classify sentiment of tweets or social media posts.
* Visualize sentiment trends over time.
* Extend with deep learning NLP models like BERT or GPT.

---

## 👨‍💻 Author

Your Name
📧 [srinidhimudumba@gmail.com](mailto:srinidhimudumba@gmail.com)
🌐 [GitHub Profile](https://github.com/Srinidhi1009)

```
