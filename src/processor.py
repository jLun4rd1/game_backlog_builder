from constants import MESSAGE_DICT
from models import MessageContentType, MessageType, GameObject, GameplayStyle
from utils import is_valid_digit, format_message


def get_user_interest(game_name: str) -> int:
    # TODO: Include try-except logic to handle ValueError before casting to int()
    interest = MESSAGE_DICT[MessageContentType.INTEREST][MessageType.INPUT]
    user_answer = input(format_message(interest.message.format(game_name=game_name)))
    if not user_answer or not is_valid_digit(user_answer, interest.n_options):
        # TODO: Handle this better
        print("Sorry, I didn't understand you well :(")
    return int(user_answer)

def get_user_gameplay_style(game_name: str) -> str:
    # TODO: Include try-except logic to handle ValueError before casting to int()
    gameplay = MESSAGE_DICT[MessageContentType.GAMEPLAY_STYLE][MessageType.INPUT]
    user_answer = input(format_message(gameplay.message.format(game_name=game_name)))
    if not user_answer or not is_valid_digit(user_answer, gameplay.n_options):
        # TODO: Handle this better
        print("Sorry, I didn't understand you well :(")
    return user_answer

def set_user_preferences(game: GameObject):
    interest = get_user_interest(game.name)
    game.interest = int(interest)

    gameplay_style = get_user_gameplay_style(game.name)
    game.gameplay_style_code = GameplayStyle(int(gameplay_style))
