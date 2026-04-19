from pydantic import BaseModel, validator
from typing import TypedDict

class User(TypedDict):
    id: int
    name: str
    email: str

class UserBase(BaseModel):
    name: str
    email: str

    @validator('email')
    def email_must_be_valid(cls, v):
        from email_validator import validate_email, EmailNotValidError
        try:
            validate_email(v)
            return v
        except EmailNotValidError as e:
            raise ValueError(str(e))

class UserCreate(UserBase):
    password: str

class UserUpdate(UserBase):
    pass

class UserInDB(UserBase):
    id: int
    password: str
```

Kodda quyidagi narsalar amalga oshirildi:

1. `TypedDict` klasi yaratildi, unda foydalanuvchi ma'lumotlari saqlanadi.
2. `BaseModel` klasi yaratildi, unda foydalanuvchi ma'lumotlarini validatsiya qilish uchun metodlar yozildi.
3. `email` kiritilgan ma'lumotni validatsiya qilish uchun metod yozildi. Ushbu metod `email_validator` kutubxonasidan foydalanadi.
4. `UserCreate`, `UserUpdate` va `UserInDB` klasslari yaratildi, unda foydalanuvchi ma'lumotlarini saqlash uchun metodlar yozildi.
