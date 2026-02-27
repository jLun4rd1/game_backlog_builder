from constants import MESSAGE_DICT
from models import MessageType, GameObject, GameplayStyle
from utils import clean_string, format_message


def set_user_interest(game: GameObject) -> int:
    # TODO: Include try-except logic to handle ValueError before casting to int()
    clean_interest_message = clean_string(MESSAGE_DICT[MessageType.INTEREST])
    user_answer = format_message(clean_interest_message.format(game_name=game.name))
    game.interest = int(user_answer)

def set_user_gameplay_style(game: GameObject) -> GameplayStyle:
    # TODO: Include try-except logic to handle ValueError before casting to int()
    clean_gameplay_message = clean_string(MESSAGE_DICT[MessageType.GAMEPLAY_STYLE])
    user_answer = format_message(clean_gameplay_message.format(game_name=game.name))
    game.gameplay_style_code = GameplayStyle(int(user_answer))

def set_user_preferences(game: GameObject):
    set_user_interest(game)
    set_user_gameplay_style(game)
