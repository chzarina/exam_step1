# app/main.py
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app import sessions
from app.database import get_db
from app.models import User

app = FastAPI()

# CORS (agar frontend alohida bo'lsa kerak bo'ladi)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Schemas
class Step1(BaseModel):
    name: str
    email: str

class Step2(BaseModel):
    phone: str

class Step3(BaseModel):
    address: str

# Step1
@app.post("/step1")
def step1(data: Step1):
    session_id = sessions.create_session(data.name, data.email)
    return {"session_id": session_id, "message": "Step 1 saqlandi"}



class Step2(BaseModel):
    session_id: str
    phone: str

@app.post("/step2")
def step2(data: Step2):
    updated = sessions.update_session(data.session_id, "phone", data.phone)
    if not updated:
        raise HTTPException(status_code=404, detail="Session topilmadi")
    return {"message": "Step 2 saqlandi"}


# Step3
@app.post("/step3")
def step3(session_id: str, data: Step3, db: Session = Depends(get_db)):
    session_data = sessions.get_session(session_id)
    if not session_data:
        raise HTTPException(status_code=404, detail="Session topilmadi")

    sessions.update_session(session_id, "address", data.address)

    # DBga yozish
    user = User(
        name=session_data["name"],
        email=session_data["email"],
        phone=session_data.get("phone"),
        address=session_data.get("address")
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    sessions.delete_session(session_id)

    return {"message": "Barcha qadamlar tugadi, ma'lumotlar bazaga yozildi", "user_id": user.id}
