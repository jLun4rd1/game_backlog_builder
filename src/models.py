from enum import Enum
from pydantic import BaseModel


class GameObject(BaseModel):
    name: str
    game_type: str
    game_image_url: str
    review_score: float
    profile_platforms: list[str]
    main_story: float
    main_extra: float
    completionist: float
    all_styles: float
    interest: int = None

class MessageType(Enum):
    INTRO = "intro"
    INTEREST = "interest"
