from pydantic import BaseModel


class LoginRequest(BaseModel):
    club_code: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    club_name: str


class TokenData(BaseModel):
    club_code: str | None = None