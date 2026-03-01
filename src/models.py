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
    profile_platforms: str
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

class MessageContentType(Enum):
    INTRO = "intro"
    ADD_GAME = "add_game"
    SUCCESS = "success"
    EDIT = "edit"
    REMOVE = "remove"
    INTEREST = "interest"
    GAMEPLAY_STYLE = "gameplay_style"
    DISPLAY = "display"
    EXIT = "exit"

class MessageType(Enum):
    INPUT = "input"
    TEXT = "text"
    OPTION = "option"

class Message(BaseModel):
    header: str
    options: list[str] = None

    @property
    def n_options(self) -> int:
        return len(self.options)

    @property
    def message(self) -> str:
        if not self.options:
            return self.header.strip()

        formatted_options = []
        for i, opt in enumerate(self.options, start=1):
            formatted_options.append(f"{i} - {opt}")
        return self.header.strip() + 2 * "\n" + "\n".join(formatted_options)
