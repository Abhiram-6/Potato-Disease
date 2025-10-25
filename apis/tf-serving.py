# from fastapi import FastAPI, File, UploadFile
# from fastapi.middleware.cors import CORSMiddleware
# import uvicorn
# import numpy as np
# from io import BytesIO
# from PIL import Image
# import tensorflow as tf
# import os

# # ------------------------------
# # FastAPI setup
# # ------------------------------
# app = FastAPI(title="Potato Disease Classifier API")

# # Allow CORS for frontend
# origins = [
#     "http://localhost",
#     "http://localhost:3000",
# ]
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=origins,
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # ------------------------------
# # Load the model
# # ------------------------------
# MODEL_PATH = "../models/potato_cnn.keras"  # Use your .keras or .h5 model
# if not os.path.exists(MODEL_PATH):
#     raise FileNotFoundError(f"Model not found at {MODEL_PATH}")

# model = tf.keras.models.load_model(MODEL_PATH)
# input_shape = model.input_shape[1:3]  # e.g., (224, 224)

# # Define your class names
# CLASS_NAMES = ["Early Blight", "Late Blight", "Healthy"]

# # ------------------------------
# # Helper function to read and preprocess image
# # ------------------------------
# def read_file_as_image(data) -> np.ndarray:
#     image = Image.open(BytesIO(data))
    
#     # Convert to RGB if model expects 3 channels
#     if image.mode != "RGB":
#         image = image.convert("RGB")
    
#     # Resize to model input
#     image = image.resize(input_shape)
    
#     # Convert to numpy array
#     img_array = np.array(image, dtype=np.float32)
    
#     # Normalize if model trained with 0-1 range
#     img_array /= 255.0
    
#     return img_array

# # ------------------------------
# # Routes
# # ------------------------------
# @app.get("/ping")
# async def ping():
#     return {"message": "Hello, I am alive"}

# @app.post("/predict")
# async def predict(file: UploadFile = File(...)):
#     # Read and preprocess image
#     img_array = read_file_as_image(await file.read())
#     img_batch = np.expand_dims(img_array, axis=0)  # Add batch dimension

#     # Make prediction
#     prediction = model.predict(img_batch)
#     predicted_class = CLASS_NAMES[np.argmax(prediction)]
#     confidence = float(np.max(prediction))

#     return {
#         "class": predicted_class,
#         "confidence": confidence
#     }

# # ------------------------------
# # Run the app
# # ------------------------------
# if __name__ == "__main__":
#     uvicorn.run(app, host="localhost", port=8000, reload=True)

from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import numpy as np
from io import BytesIO
from PIL import Image
import tensorflow as tf
import os

app = FastAPI(title="Potato Disease Classifier API")

origins = [
    "http://localhost",
    "http://localhost:3000",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------------------
# Load the model
# ------------------------------
MODEL_PATH = "../models/potato_cnn.keras" # make sure path is correct
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Model not found at {MODEL_PATH}")

model = tf.keras.models.load_model(MODEL_PATH)
input_shape = model.input_shape[1:3]

CLASS_NAMES = ["Early Blight", "Late Blight", "Healthy"]

# ------------------------------
# Helper: read + preprocess image
# ------------------------------
def read_file_as_image(data) -> np.ndarray:
    image = Image.open(BytesIO(data))
    if image.mode != "RGB":
        image = image.convert("RGB")
    image = image.resize(input_shape)
    img_array = np.array(image, dtype=np.float32)
    img_array /= 255.0
    return img_array

# ------------------------------
# Routes
# ------------------------------
@app.get("/ping")
async def ping():
    return {"message": "Hello, I am alive"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    img_array = read_file_as_image(await file.read())
    img_batch = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_batch)
    predicted_class = CLASS_NAMES[np.argmax(prediction)]
    confidence = float(np.max(prediction))

    return {
        "filename": file.filename,   # ✅ include original file name
        "predicted_class": predicted_class,
        "confidence": confidence
    }

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000, reload=True)
