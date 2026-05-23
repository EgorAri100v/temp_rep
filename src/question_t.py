import csv
import string
from nltk.stem import SnowballStemmer

stemmer = SnowballStemmer("russian")

questions = []
with open('questions.csv', mode='r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        questions.append({
            'question': row['Вопрос'],
            'answer': row['Ответ']
        })


def preprocess(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    res = text.split()
    for word in res:
        word = stemmer.stem(word)
    return set(res)


for q in questions:
    q['keywords'] = preprocess(q['question'] + ' ' + q['answer'])


def get_answer(user_input):
    user_keywords = preprocess(user_input)
    best_match = None
    max_score = 0

    for q in questions:
        common = len(user_keywords & q['keywords'])
        if common > max_score:
            max_score = common
            best_match = q
    return best_match['answer'] if best_match and max_score > 0 else "Ответ не найден."