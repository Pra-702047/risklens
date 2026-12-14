from fastapi import APIRouter, Depends
from google.cloud.firestore import Client
from app.core.database import get_db
from app.modules.users.schemas import OTPRequest, OTPVerify
from app.modules.users import service

router = APIRouter()


@router.post("/login")
def request_otp(payload: OTPRequest, db: Client = Depends(get_db)):
    otp = service.issue_otp(db, payload.phone)
    return {"message": "OTP sent", "dev_otp": otp}


@router.post("/verify-otp")
def verify_otp(payload: OTPVerify, db: Client = Depends(get_db)):
    token = service.verify_and_login(db, payload.phone, payload.otp)
    return {"access_token": token, "token_type": "bearer"}
