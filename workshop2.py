import re
import string
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.stem import WordNetLemmatizer

import time
#read file
start = time.time()
with open("IMDB Dataset.csv", 'r', encoding='utf-8') as f:
        data = f.read()

data = data.replace("<br />", " ")

data = data.replace(",", " ")
data = re.sub(r"\d+", "", data)
data = data.lower()

sentences = sent_tokenize(data)
data = data.translate(str.maketrans("", "", string.punctuation))
data = re.sub(r"\s+", " ", data).strip()

sentences = [
    s.translate(str.maketrans("", "", string.punctuation)) for s in sentences
]
sentences = [re.sub(r"\s+", " ", s).strip() for s in sentences]

lemmatizer = WordNetLemmatizer()
tokens = word_tokenize(data)
words = [lemmatizer.lemmatize(token) for token in tokens]

with open("words.txt", "w", encoding="utf-8") as f:
        for i, word in enumerate(words, 1):
            f.write(f"{word}\n")
            
with open("sentences.txt", "w", encoding="utf-8") as f:
        for i, sentence in enumerate(sentences, 1):
            f.write(f"{sentence.strip()}\n")
           
with open("cleaned.txt", "w", encoding="utf-8") as f:
        f.write(data)  
end = time.time()

print(f"Processing time: {end - start:.4f} seconds")