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
    review_score: float
    profile_platforms: list[str]
    main_story: float
    main_extra: float
    completionist: float
    all_styles: float
    interest: int = None
    gameplay_style: GameplayStyle = None

    @property
    def gameplay_style_time(self) -> float:
        """Returns the time based on the selected gameplay style."""
        if self.gameplay_style == GameplayStyle.COMPLETIONIST:
            return self.completionist
        elif self.gameplay_style == GameplayStyle.MAIN_EXTRA:
            return self.main_extra
        # Defaults to main_story
        return self.main_story

class MessageType(Enum):
    INTRO = "intro"
    INTEREST = "interest"
    GAMEPLAY_STYLE = "gameplay_style"
