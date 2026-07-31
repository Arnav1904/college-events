from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ClubResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    club_code: str
    display_name: str
    created_at: datetime