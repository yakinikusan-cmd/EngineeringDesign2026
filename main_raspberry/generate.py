import json
from janome_func import divide
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC
import joblib

with open('kokkuri_data.json',mode = 'r', encoding = "utf-8") as json_open:
    json_load = json.load(json_open)

x = []
y = []

for i in json_load:
    for j in i['questions']:
        x.append(j)
        y.append(i['id'])

vectorizer = TfidfVectorizer(token_pattern= None, tokenizer = divide)
pipe = Pipeline([('vectorize', vectorizer), ('svc', LinearSVC(dual = 'auto'))])
pipe.fit(x, y)

joblib.dump(pipe, 'pipe.joblib')