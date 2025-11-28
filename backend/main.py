from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from pymongo import MongoClient
from dotenv import load_dotenv
from PIL import Image
import numpy as np
import uuid
import os

load_dotenv()

# MONGO CONNECTION
MONGO_URL = os.getenv("MONGO_URL")
client = MongoClient(MONGO_URL)
db = client["user_db"]
users_collection = db["users"]

# Ensure folder exists
os.makedirs("encrypted", exist_ok=True)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------ REGISTER MODEL ------------
class RegisterUser(BaseModel):
    username: str
    password: str

# ------------ LOGIN MODEL ------------
class LoginUser(BaseModel):
    username: str
    password: str

# ------------ REGISTER API ------------
@app.post("/register")
def register(user: RegisterUser):
    if users_collection.find_one({"username": user.username}):
        raise HTTPException(status_code=400, detail="Username already exists")

    users_collection.insert_one({
        "username": user.username,
        "password": user.password    # SIMPLE PASSWORD (no hashing)
    })

    return {"message": "Registered successfully"}

# ------------ LOGIN API ------------
@app.post("/login")
def login(user: LoginUser):
    db_user = users_collection.find_one({"username": user.username})

    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid username or password")

    if db_user["password"] != user.password:
        raise HTTPException(status_code=400, detail="Invalid username or password")

    return {"message": "Login successful"}

# ------------ HIDE TEXT FUNCTION ------------
def hide_text_in_image(image: Image.Image, message: str) -> Image.Image:
    img = np.array(image)
    binary_message = ''.join(format(ord(c), '08b') for c in message)
    binary_message += '1111111111111110'  # End marker

    flat = img.flatten()
    if len(binary_message) > len(flat):
        raise ValueError("Message too large for image")

    for i in range(len(binary_message)):
        flat[i] = (flat[i] & 0b11111110) | int(binary_message[i])

    encrypted_img = flat.reshape(img.shape)
    return Image.fromarray(encrypted_img)

# ------------ ENCRYPT API ------------
@app.post("/encrypt")
async def encrypt_image(image: UploadFile, text: str = Form(...)):
    original = Image.open(image.file).convert("RGB")
    encrypted = hide_text_in_image(original, text)

    filename = f"encrypted_{uuid.uuid4().hex}.png"
    filepath = f"./encrypted/{filename}"
    encrypted.save(filepath)

    return FileResponse(filepath, media_type="image/png", filename=filename)

# ------------ EXTRACT TEXT FUNCTION ------------
def extract_text_from_image(image: Image.Image) -> str:
    img = np.array(image)
    flat = img.flatten()

    bits = [str(flat[i] & 1) for i in range(len(flat))]
    binary_str = ''.join(bits)

    eof = "1111111111111110"
    end_index = binary_str.find(eof)

    if end_index == -1:
        return "No hidden message found"

    binary_message = binary_str[:end_index]

    message = ""
    for i in range(0, len(binary_message), 8):
        message += chr(int(binary_message[i:i+8], 2))

    return message

# ------------ DECRYPT API ------------
@app.post("/decrypt")
async def decrypt_image(image: UploadFile):
    uploaded = Image.open(image.file).convert("RGB")
    message = extract_text_from_image(uploaded)
    return {"message": message}
