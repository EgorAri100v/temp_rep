import csv
import string
import nltk
from nltk.stem import SnowballStemmer
from nltk.corpus import stopwords

def preprocess(text):
    stop_words = set(stopwords.words("russian"))
    stemmer = SnowballStemmer("russian")
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    res = []
    for word in text.split():
        if word not in stop_words:
            res.append(stemmer.stem(word))
    return set(res)

def get_answer(user_input):
    try:
        nltk.data.find("corpora/stopwords")
    except LookupError:
        nltk.download("stopwords")
    
    questions = []
    with open('questions.csv', mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:     
            questions.append({
                'question': row['Вопрос'],
                'answer': row['Ответ']
            })
    
    for q in questions:
        q['keywords'] = preprocess(q['question'] + ' ' + q['answer'])

    user_keywords = preprocess(user_input)
    best_match = None
    max_score = 0
    for q in questions:
        common = len(user_keywords & q['keywords'])
        if common > max_score:
            max_score = common
            best_match = q
    return best_match['answer'] if best_match and max_score > 0 else "Ответ не найден."