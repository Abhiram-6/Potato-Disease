from fastapi import FastAPI
from enum import Enum


app = FastAPI()

# Root endpoint
@app.get("/hello/{name}")
# def read_root():
#     return {"message": "Hello, Potato Disease App!"}

# # Example endpoint
# @app.get("/predict")
# def predict():
#     return {"prediction": "Not implemented yet"}
def hello(name):
    return f"welcome {name}"

food_items = {
    'indian' : [ "Samosa", "Dosa" ],
    'american' : [ "Hot Dog", "Apple Pie"],
    'italian' : [ "Ravioli", "Pizza"]
}

@app.get("/get_items/{cuisine}")
async def get_items(cuisine):
    return food_items.get(cuisine)

coupon_code = {
    1: '10%',
    2: '20%',
    3: '30%'
}

@app.get("/get_coupon/{code}")
async def get_items(code: int):
    return { 'discount_amount': coupon_code.get(code) }