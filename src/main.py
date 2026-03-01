import pandas as pd
from constants import MESSAGE_DICT, MAX_OPTIONS_FOR_INTRO
from models import MessageContentType, MessageType, Message
from scraper import search_for_game
from processor import set_user_preferences
from database import add_game_to_backlog, get_previous_df
from utils import format_message, is_valid_digit, display_dataframe


def handle_add_game(previous_df: pd.DataFrame):
    add_game = MESSAGE_DICT[MessageContentType.ADD_GAME][MessageType.INPUT]
    game_input = input(format_message(add_game.message))
    game_object = search_for_game(game_input)
    set_user_preferences(game_object)
    add_game_to_backlog(game_object, previous_df)
    success = MESSAGE_DICT[MessageContentType.ADD_GAME][MessageType.SUCCESS]
    print(format_message(success.message.format(game_name=game_object.name)))

def handle_exit_program():
    exit = MESSAGE_DICT[MessageContentType.EXIT][MessageType.TEXT]
    print(format_message(exit.message))

def handle_has_previous_df(intro: Message):
    if intro.n_options == MAX_OPTIONS_FOR_INTRO:
        return
    exit_message = intro.options.pop()
    edit = MESSAGE_DICT[MessageContentType.EDIT][MessageType.OPTION]
    remove = MESSAGE_DICT[MessageContentType.REMOVE][MessageType.OPTION]
    intro.options.append(edit.message)
    intro.options.append(remove.message)
    intro.options.append(exit_message)

def main():
    exit_program = False
    while not exit_program:
        previous_df = get_previous_df()
        intro = MESSAGE_DICT[MessageContentType.INTRO][MessageType.INPUT]
        if not previous_df.empty:
            handle_has_previous_df(intro)

        user_choice = input(format_message(intro.message))
        if not user_choice or not is_valid_digit(user_choice, intro.n_options):
            # TODO: Handle this better
            print("Sorry, I didn't understand you well :(")
        elif int(user_choice) == 1:
            handle_add_game(previous_df)
        elif int(user_choice) == 2 and intro.n_options == MAX_OPTIONS_FOR_INTRO:
            pass
        elif int(user_choice) == 3 and intro.n_options == MAX_OPTIONS_FOR_INTRO:
            pass
        else:
            exit_program = True
            handle_exit_program()

if __name__ == "__main__":
    main()
