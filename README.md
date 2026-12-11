# 🤖 AI-Based FAQ Chatbot

An AI-powered FAQ chatbot developed using Python and Machine Learning that understands user queries through TF-IDF, Cosine Similarity, and Fuzzy Matching to provide relevant answers instantly.

## 📌 Project Overview

The AI FAQ Chatbot is designed to answer frequently asked questions automatically. It matches user queries with predefined questions stored in a JSON file and returns the most relevant answer.

This project was developed as **Task 3 during my AI Internship at CodeAlpha**.

## ✨ Features

- 💬 Answers frequently asked questions automatically.
- 🧠 Uses TF-IDF for text feature extraction.
- 🔍 Uses Cosine Similarity to identify relevant questions.
- 🎯 Uses Fuzzy Matching to handle differently phrased queries.
- 📂 Stores FAQ data in a JSON file.
- ⚡ Provides quick and relevant responses.
- 🛠️ Handles unmatched queries appropriately.

## 🛠️ Technologies Used

- **Python** – Core programming language
- **Scikit-learn** – Machine Learning and text processing
- **TF-IDF Vectorizer** – Text feature extraction
- **Cosine Similarity** – Query similarity calculation
- **Fuzzy Matching** – Approximate text matching
- **JSON** – FAQ data storage

## 📁 Project Structure

```text
AI-FAQ-Chatbot/
│
├── app.py
├── faqs.json
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI-FAQ-Chatbot.git
```

### 2. Navigate to the Project Folder

```bash
cd AI-FAQ-Chatbot
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

## 🔄 How It Works

1. The chatbot loads predefined FAQ questions and answers from `faqs.json`.
2. User input is preprocessed using text cleaning techniques.
3. TF-IDF converts the FAQ questions into numerical features.
4. Cosine Similarity identifies the most relevant question.
5. Fuzzy Matching helps identify similar queries with different wording.
6. The chatbot returns the corresponding answer.

## 🎯 Example

**User:** How can I pay my college fees?

**Chatbot:** Returns the relevant fee payment information stored in the FAQ dataset.

## 🚀 Future Improvements

- Integrate a larger FAQ dataset.
- Add multilingual support.
- Develop a web-based chatbot interface.
- Improve query understanding and response accuracy.
- Integrate advanced Natural Language Processing techniques.

## 👨‍💻 Internship Details

**Organization:** CodeAlpha  
**Domain:** Artificial Intelligence  
**Task:** Task 3 – AI FAQ Chatbot

## 🙏 Acknowledgement

I would like to thank **CodeAlpha** for providing this opportunity to learn and gain practical experience in Artificial Intelligence and Machine Learning.

---

⭐ If you find this project interesting, feel free to explore the repository!
