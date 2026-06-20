from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
nltk.download('punkt', quiet=True)

faqs = {
    "What is your name?": "I am a FAQ Chatbot created for CodeAlpha internship.",
    "What is AI?": "AI stands for Artificial Intelligence. It enables machines to learn and think like humans.",
    "What is machine learning?": "Machine Learning is a subset of AI where machines learn from data automatically.",
    "What is Python?": "Python is a popular programming language used for AI, web development and more.",
    "What is deep learning?": "Deep Learning is a type of ML using neural networks with many layers.",
    "Who created you?": "I was created as part of CodeAlpha AI Internship project.",
    "What can you do?": "I can answer frequently asked questions using AI techniques.",
    "What is NLP?": "NLP stands for Natural Language Processing - it helps computers understand human language."
}

questions = list(faqs.keys())
answers = list(faqs.values())

vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)

print("=== FAQ Chatbot ===")
print("Type your question (or 'quit' to exit)\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == 'quit':
        print("Bye!")
        break
    
    user_vector = vectorizer.transform([user_input])
    similarities = cosine_similarity(user_vector, question_vectors)
    best_match = similarities.argmax()
    
    if similarities[0][best_match] > 0.1:
        print(f"Bot: {answers[best_match]}\n")
    else:
        print("Bot: Sorry, I don't understand. Please try again.\n")
        