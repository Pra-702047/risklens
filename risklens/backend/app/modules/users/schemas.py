from pydantic import BaseModel


class OTPRequest(BaseModel):
    phone: str


class OTPVerify(BaseModel):
    phone: str
    otp: str


class UserOut(BaseModel):
    id: str
    name: str
    phone: str
    role: str
