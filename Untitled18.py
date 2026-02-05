#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import nltk
import random
import string

nltk.download('punkt')

responses = {
    "greeting": ["Hello!", "Hi there!", "Hey! How can I help you?"],
    "goodbye": ["Goodbye!", "See you later!", "Have a nice day!"],
    "thanks": ["You're welcome!", "No problem!", "Happy to help!"],
    "name": ["I am an NLP Chatbot.", "You can call me ChatBot."],
    "default": ["Sorry, I didn't understand that.", "Can you rephrase your question?"]
}

def preprocess(text):
    text = text.lower()
    tokens = nltk.word_tokenize(text)
    return tokens

def get_intent(tokens):
    if any(word in tokens for word in ["hi", "hello", "hey"]):
        return "greeting"
    elif any(word in tokens for word in ["bye", "exit", "quit"]):
        return "goodbye"
    elif any(word in tokens for word in ["thanks", "thank", "thankyou"]):
        return "thanks"
    elif any(word in tokens for word in ["name", "who"]):
        return "name"
    else:
        return "default"

def chatbot():
    print("Chatbot: Hello! Type 'exit' to end the chat.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Chatbot:", random.choice(responses["goodbye"]))
            break

        tokens = preprocess(user_input)
        intent = get_intent(tokens)
        print("Chatbot:", random.choice(responses[intent]))

chatbot()


# In[ ]:




