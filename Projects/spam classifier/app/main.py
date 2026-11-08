from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
import pickle
import nltk
from nltk.corpus import stopwords
import string 
from nltk.stem.porter import PorterStemmer

app = FastAPI()
ps = PorterStemmer()
def transform_text(text):
    text = text.lower()
    text = nltk.word_tokenize(text)
    y = []
    for i in text:
        if i.isalnum():
            y.append(i)
    text = y[:]
    y.clear()

    for i in text:
        if i not in stopwords.words("english") and i not in string.punctuation:
            y.append(i)

    text =y[:]
    y.clear()

    for i in text:
        y.append(ps.stem(i))
    return " ".join(y)

model = pickle.load(open("spam_classifier.pkl","rb"))
vectorizer = pickle.load(open('vectorizer.pkl', 'rb'))


class EmailRequest(BaseModel):
    email_text: str
    
def classify_email(text: str) -> str:
    if not text.strip():
        raise ValueError("Email canot be empty")
    cleaned_text = transform_text(text)
    transform =  vectorizer.transform([cleaned_text]).toarray()
    prediction = model.predict(transform)[0]

    if prediction == 1 :
        return "Spam"
    else:
        return "Not Spam"
    

@app.post("/predict")
async def prediction(request: EmailRequest):
    try:
       prediction = classify_email(request.email_text)
       return {"result":prediction}
    except ValueError as e :
        raise HTTPException(status_code=400,detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))