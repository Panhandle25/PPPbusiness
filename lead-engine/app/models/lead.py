from pydantic import BaseModel

class Lead(BaseModel):
    business_name: str
    website: str | None = None
    city: str | None = None
    phone: str | None = None
    email: str | None = None
    score: int = 0