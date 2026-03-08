import pandas as pd
from constants import MESSAGE_DICT, MAX_OPTIONS_FOR_INTRO, COLUMNS_TO_DISPLAY
from models import MessageContentType, MessageType, Message
from scraper import search_for_game
from processor import set_user_preferences
from database import add_game_to_backlog, get_previous_df, remove_game_from_backlog, edit_game_in_backlog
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

def handle_remove_game(previous_df: pd.DataFrame):
    display_dataframe(previous_df[COLUMNS_TO_DISPLAY])

    remove = MESSAGE_DICT[MessageContentType.REMOVE][MessageType.INPUT].model_copy()
    remove.header += f"\nInput a number from 1 to {len(previous_df)}"
    remove.options = previous_df["name"].values
    game_index = input(format_message(remove.message))
    if not game_index or not is_valid_digit(game_index, remove.n_options):
        # TODO: Handle this better
        print("Sorry, I didn't understand you well")
    game_index = int(game_index)
    game_name = previous_df["name"][game_index - 1]
    remove_game_from_backlog(previous_df, game_index)
    success = MESSAGE_DICT[MessageContentType.REMOVE][MessageType.SUCCESS]
    print(format_message(success.message.format(game_name=game_name)))

def handle_edit_game(previous_df: pd.DataFrame):
    display_dataframe(previous_df[COLUMNS_TO_DISPLAY])

    edit = MESSAGE_DICT[MessageContentType.EDIT][MessageType.INPUT].model_copy()
    edit.header += f"\nInput a number from 1 to {len(previous_df)}"
    edit.options = previous_df["name"].values
    game_index = input(format_message(edit.message))
    if not game_index or not is_valid_digit(game_index, edit.n_options):
        # TODO: Handle this better
        print("Sorry, I didn't understand you well")
    game_index = int(game_index) - 1
    game_name = previous_df["name"][game_index]
    edit_game_in_backlog(previous_df, game_index)
    success = MESSAGE_DICT[MessageContentType.EDIT][MessageType.SUCCESS]
    print(format_message(success.message.format(game_name=game_name)))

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
            handle_edit_game(previous_df)
        elif int(user_choice) == 3 and intro.n_options == MAX_OPTIONS_FOR_INTRO:
            handle_remove_game(previous_df)
        else:
            exit_program = True
            handle_exit_program()

if __name__ == "__main__":
    main()
