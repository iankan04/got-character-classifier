from transformers import AutoTokenizer, AutoModelForSequenceClassification
import numpy as np
import pickle

# Load everything
with open('logistic-classifier/got_character_model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('logistic-classifier/got_vectorizer.pkl', 'rb') as f:
    vectorizer = pickle.load(f)

print("✓ Model loaded successfully!")

characters = ['CERSEI', 'DAENERYS', 'JAIME', 'JON', 'TYRION']


def predict(text):
    text_tfidf = vectorizer.transform([text])
    prediction = model.predict(text_tfidf)[0]
    probabilities = model.predict_proba(text_tfidf)[0]

    top_3_idx = np.argsort(probabilities)[-3:][::-1]
    
    print(f"\nInput: '{text}'")
    print(f"Predicted: {prediction}")
    print("\nTop 3 predictions:")
    for idx in top_3_idx:
        print(f"  {characters[idx]}: {probabilities[idx]:.2%}")
    
    return prediction

while True:

    user_input = input("\nWhat dialogue would you like me to analyze: \n")

    predict(user_input)