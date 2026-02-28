from constants import MESSAGE_DICT
from models import MessageType
from scraper import search_for_game
from processor import set_user_preferences
from database import add_game_to_backlog, get_previous_df
from utils import format_message, is_valid_digit


def handle_add_game(previous_df: pd.DataFrame):
    add_game = MESSAGE_DICT[MessageType.ADD_GAME]
    game_input = input(format_message(add_game.message))
    game_object = search_for_game(game_input)
    set_user_preferences(game_object)
    add_game_to_backlog(game_object, previous_df)
    success = MESSAGE_DICT[MessageType.SUCCESS]
    print(format_message(success.message.format(game_name=game_object.name)))

def handle_exit_program():
    exit = MESSAGE_DICT[MessageType.EXIT]
    print(format_message(exit.message))

def main():
    exit_program = False
    previous_df = get_previous_df()
    while not exit_program:
        intro = MESSAGE_DICT[MessageType.INTRO]
        user_choice = input(format_message(intro.message))
        if not user_choice or not is_valid_digit(user_choice, intro.n_options):
            # TODO: Handle this better
            print("Sorry, I didn't understand you well :(")
        elif int(user_choice) == 1:
            handle_add_game(previous_df)
        else:
            exit_program = True
            handle_exit_program()

if __name__ == "__main__":
    main()
