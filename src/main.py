from constants import MESSAGE_DICT
from models import MessageType
from scraper import search_for_game
from database import append_game_data_to_csv
from utils import clean_string, format_message


def main():
    game_input = format_message(MESSAGE_DICT[MessageType.INTRO])
    if not game_input:
        # Handle this better
        print("Sorry, I can't search for an empty name :(")

    game_object = search_for_game(game_input)
    clean_interest_message = clean_string(MESSAGE_DICT[MessageType.INTEREST])
    user_interest = format_message(clean_interest_message.format(game_name=game_object.name))
    append_game_data_to_csv(game_object, user_interest)

if __name__ == "__main__":
    main()
