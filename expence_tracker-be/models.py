from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Literal
from datetime import datetime


class Login(BaseModel):
    email: EmailStr
    password: str


class User(BaseModel):
    user_name: str
    email: EmailStr
    password: str
    confirm_password: str


class CreateAccount(BaseModel):
    user_id:str
    account_name: str
    # type: Literal["bank", "cash", "wallet", "credit_card"]
    type: str

    balance: float
    currency: str = "INR"


class UpdateAccount(BaseModel):
    account_id: str
    account_name: Optional[str] = None
    # type: Optional[Literal["bank", "cash", "wallet", "credit_card"]] = None
    type: Optional[list] = None


class Attachment(BaseModel):
    file_url: str
    file_type: str
    file_name: str


class ManualTransaction(BaseModel):
    user_id: str
    account_id: str
    type: Literal["expense", "income"]
    amount: float

    note: Optional[str] = None
    tags: Optional[List[str]] = Field(default_factory=list)
    payment_method: Optional[Literal["cash", "bank", "upi", "card"]] = None
    transaction_date: Optional[datetime] = None
    attachments: Optional[List["Attachment"]] = Field(default_factory=list)