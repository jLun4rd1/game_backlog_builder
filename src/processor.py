from constants import MESSAGE_DICT
from models import MessageContentType, MessageType, GameObject, GameplayStyle
from utils import is_valid_digit, format_message


def set_user_interest(game: GameObject) -> int:
    # TODO: Include try-except logic to handle ValueError before casting to int()
    interest = MESSAGE_DICT[MessageContentType.INTEREST][MessageType.INPUT]
    user_answer = input(format_message(interest.message.format(game_name=game.name)))
    if not user_answer or not is_valid_digit(user_answer, interest.n_options):
        # TODO: Handle this better
        print("Sorry, I didn't understand you well :(")
    game.interest = int(user_answer)

def set_user_gameplay_style(game: GameObject) -> GameplayStyle:
    # TODO: Include try-except logic to handle ValueError before casting to int()
    gameplay = MESSAGE_DICT[MessageContentType.GAMEPLAY_STYLE][MessageType.INPUT]
    user_answer = input(format_message(gameplay.message.format(game_name=game.name)))
    if not user_answer or not is_valid_digit(user_answer, gameplay.n_options):
        # TODO: Handle this better
        print("Sorry, I didn't understand you well :(")
    game.gameplay_style_code = GameplayStyle(int(user_answer))

def set_user_preferences(game: GameObject):
    set_user_interest(game)
    set_user_gameplay_style(game)
