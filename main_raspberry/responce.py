import joblib
import json
from sklearn.svm import LinearSVC

def res():
    #pipe.joblibから読み込む
    loaded_model = joblib.load("pipe.joblib")

    question = input("質問を入力してください：")

    if question == "test":
        return "あおかこさそたとなのはほまもやゆよわをん"
    #kokkuri_data.jsonを開く
    with open('kokkuri_data.json',mode = 'r', encoding = "utf-8") as json_open:
        json_load = json.load(json_open)

    #最も近いものの確信度を計算する 
    prob = sorted(loaded_model.decision_function([question])[0], reverse = True)

    #確信度で回答を変える
    if prob[0] < -0.2 or prob[0] - prob[1] <= 0.2:
        return "わからぬ"
    else:
        rep = loaded_model.predict([question])[0]
        for i in json_load:
            if i['id'] == rep:
                return i['answer']
        return "わからぬ"
        