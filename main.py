from fastapi import FastAPI
import uvicorn
import joblib
from pydantic import BaseModel

model = joblib.load('model.pkl')
scaler = joblib.load('scaler.pkl')

avocado_app = FastAPI()

class AvocadoSchema(BaseModel):
    firmness: float
    hue: float
    saturation: float
    brightness: float
    color_category: str
    sound_db: float
    weight_g: float
    size_cm3: float


@avocado_app.post("/predict")
async def avocado_predict(avocado: AvocadoSchema):
    avocado_dict = avocado.dict()

    color = avocado_dict.pop('color_category')
    color1_0 = [
        1 if color == 'black' else 0,
        1 if color == 'dark green' else 0,
        1 if color == 'green' else 0,
        1 if color == 'purple' else 0,
    ]

    data = list(avocado_dict.values()) + color1_0

    scaled_data = scaler.transform([data])
    pred = model.predict(scaled_data)[0]

    return {'predicted_ripeness': pred}


if __name__ == "__main__":
    uvicorn.run(avocado_app, host="127.0.0.1", port=8000)





