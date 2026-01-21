import joblib,os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LinearRegression
import numpy as np

MODEL_PATH='expenses/ml_model.pkl'
VECTORIZER_PATH='expenses/vectorizer.pkl'
PREDICTOR_PATH='expenses/predictor.pkl'

def train_model():
    data=[('grocery','food'),('bus','transport'),('movie','entertainment'),('electric bill','utilities')]
    X_text,y=zip(*data)
    vectorizer=TfidfVectorizer()
    X=vectorizer.fit_transform(X_text)
    model=MultinomialNB()
    model.fit(X,y)
    joblib.dump(model,MODEL_PATH)
    joblib.dump(vectorizer,VECTORIZER_PATH)

    months=np.array([1,2,3,4,5,6]).reshape(-1,1)
    expenses=np.array([100,120,140,160,180,200])
    predictor=LinearRegression().fit(months,expenses)
    joblib.dump(predictor,PREDICTOR_PATH)

def classify_expense(desc):
    if not os.path.exists(MODEL_PATH):
        train_model()
    model=joblib.load(MODEL_PATH)
    vectorizer=joblib.load(VECTORIZER_PATH)
    return model.predict(vectorizer.transform([desc]))[0]

def predict_monthly_expense(month):
    if not os.path.exists(PREDICTOR_PATH):
        train_model()
    predictor=joblib.load(PREDICTOR_PATH)
    return predictor.predict([[month]])[0]
