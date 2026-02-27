from constants import MESSAGE_DICT
from models import MessageType
from scraper import search_for_game
from processor import set_user_preferences
from database import turn_game_data_into_excel
from utils import format_message


def main():
    game_input = format_message(MESSAGE_DICT[MessageType.INTRO])
    if not game_input:
        # Handle this better
        print("Sorry, I can't search for an empty name :(")

    game_object = search_for_game(game_input)
    set_user_preferences(game_object)
    turn_game_data_into_excel(game_object)

if __name__ == "__main__":
    main()
