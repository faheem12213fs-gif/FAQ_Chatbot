
import json
import re
from difflib import SequenceMatcher

from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity

# Load FAQ data
with open("faqs.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)


# Text preprocessing
def preprocess(text):
    text = text.lower()
    words = re.findall(r'\w+', text)

    # Remove unnecessary words
    words = [
        word for word in words
        if word not in ENGLISH_STOP_WORDS
    ]

    return " ".join(words)


# Prepare FAQ questions and alternative questions
faq_questions = []
faq_answers = []

for faq in faqs:

    questions = [faq["question"]]

    # Support alternative question formats
    questions.extend(faq.get("variations", []))

    for question in questions:
        faq_questions.append(preprocess(question))
        faq_answers.append(faq["answer"])


# TF-IDF vectorization
vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    analyzer="word"
)

faq_vectors = vectorizer.fit_transform(faq_questions)


# Chatbot function
def chatbot(user_question):

    user_text = preprocess(user_question)

    if not user_text.strip():
        return "Please enter a valid question."

    user_vector = vectorizer.transform([user_text])

    # Calculate TF-IDF similarity
    similarity = cosine_similarity(
        user_vector, faq_vectors
    )[0]

    best_match = similarity.argmax()
    tfidf_score = similarity[best_match]

    # Calculate fuzzy similarity
    fuzzy_scores = [
        SequenceMatcher(None, user_text, question).ratio()
        for question in faq_questions
    ]

    fuzzy_match = max(
        range(len(fuzzy_scores)),
        key=lambda i: fuzzy_scores[i]
    )

    fuzzy_score = fuzzy_scores[fuzzy_match]

    # Select the strongest match
    if tfidf_score >= 0.20 and tfidf_score >= fuzzy_score * 0.5:
        best_index = best_match
        score = tfidf_score

    elif fuzzy_score >= 0.55:
        best_index = fuzzy_match
        score = fuzzy_score

    else:
        return "Sorry, I could not find a matching answer. Please try another question."

    if score < 0.20:
        return "Sorry, I could not find a matching answer."

    return faq_answers[best_index]


# Main chatbot interface
print("\n================================")
print("       FAQ AI CHATBOT")
print("================================")
print("Ask your questions (type exit to stop)")

while True:

    user_question = input("\nYou: ")

    if user_question.lower().strip() == "exit":
        print("Chatbot: Goodbye!")
        break

    answer = chatbot(user_question)

    print("Chatbot:", answer)
