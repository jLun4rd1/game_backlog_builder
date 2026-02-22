from enum import Enum
from pydantic import BaseModel


class GameplayStyle(Enum):
    MAIN_STORY = 1
    MAIN_EXTRA = 2
    COMPLETIONIST = 3

class GameObject(BaseModel):
    name: str
    game_type: str
    game_image_url: str
    profile_platforms: list[str]
    review_score: float
    main_story: float
    main_extra: float
    completionist: float
    interest: int = None
    gameplay_style_code: GameplayStyle = None

    @property
    def gameplay_style_string(self) -> str:
        """Returns the string representation of a gameplay style."""
        if self.gameplay_style_code == GameplayStyle.COMPLETIONIST:
            return "completionist"
        elif self.gameplay_style_code == GameplayStyle.MAIN_EXTRA:
            return "main_extra"
        # Defaults to main_story
        return "main_story"

class MessageType(Enum):
    INTRO = "intro"
    INTEREST = "interest"
    GAMEPLAY_STYLE = "gameplay_style"
