from constants import MESSAGE_DICT
from models import MessageType, GameObject, GameplayStyle
from scraper import search_for_game
from database import append_game_data_to_csv
from utils import clean_string, format_message


def set_user_interest(game: GameObject) -> int:
    clean_interest_message = clean_string(MESSAGE_DICT[MessageType.INTEREST])
    user_answer = format_message(clean_interest_message.format(game_name=game.name))
    game.interest = int(user_answer)

def set_user_gameplay_style(game: GameObject) -> GameplayStyle:
    clean_gameplay_message = clean_string(MESSAGE_DICT[MessageType.GAMEPLAY_STYLE])
    user_answer = format_message(clean_gameplay_message.format(game_name=game.name))
    game.gameplay_style = GameplayStyle(int(user_answer))

def set_user_preferences(game: GameObject):
    set_user_interest(game)
    set_user_gameplay_style(game)

def main():
    game_input = format_message(MESSAGE_DICT[MessageType.INTRO])
    if not game_input:
        # Handle this better
        print("Sorry, I can't search for an empty name :(")

    game_object = search_for_game(game_input)
    set_user_preferences(game_object)
    append_game_data_to_csv(game_object)

if __name__ == "__main__":
    main()
