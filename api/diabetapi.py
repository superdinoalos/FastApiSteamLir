from fastapi import APIRouter
import joblib
from streamcolab.database.schema import DiabetSchema

diabet_router = APIRouter(prefix='/predict_diabet', tags=['/predict_diabet'])

model = joblib.load('streamcolab/scaler_model/log_diabets_model.pkl')
scaler = joblib.load('streamcolab/scaler_model/scaler_diabets.pkl')



@diabet_router.post('/')
async def predict(diabet: DiabetSchema):
    diabet_dict = diabet.dict()

    features = list(diabet_dict.values())
    scaled_data = scaler.transform([features])
    print(model.predict(scaled_data))
    pred = model.predict(scaled_data)[0]
    if pred == 1:
        pred = 'Диабет'
    else:
        pred = 'Нет Диабета'
    return {'Predict': pred}