from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
from model.predicted import predict_output,model,MODEL_VERSION
import pandas as pd


app = FastAPI()



@app.get('/')
def home():
    return {'Home':'Insurance Primum Predictor'}

@app.get('/health')
def health_check():
    return {
        'status':'OK',
        'version':MODEL_VERSION,
        'model_loaded': model is None
    }

@app.post('/predict')
def predict_premium(data: UserInput):
    user_input = pd.DataFrame([{
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }])
    try :
        prediction = predict_output(user_input)
        return JSONResponse(status_code=200, content={'predicted_category': prediction})
    except Exception as e:
        return JSONResponse(status_code=500,content=str(e))




