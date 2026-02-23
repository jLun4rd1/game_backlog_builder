import pandas as pd
from models import GameObject
from constants import ALPHABET


def get_full_dataframe(game: GameObject) -> pd.DataFrame:
    df = pd.DataFrame([game.model_dump(exclude="gameplay_style_code")])
    row = len(df) + 1
    df["gameplay_style"] = game.gameplay_style_string
    df["game_image_url"] = get_game_image_url_formula(df)
    df["priority_score"] = get_priority_score_formula(df, row)
    return df

def get_priority_score_formula(df: pd.DataFrame, row: int) -> str:
    """
    Gets priority score for a game, which will be used as sorting parameter
    when deciding what game to play next. This information depends on the chosen
    gameplay_style.The base formula is as follows:
    
    Score = Review * (5 - Interest) / log10(TimeToBeat + 1)
    
    Review: Community Review Score
    Interest: Your interest according to constants.MESSAGE_DICT[MessageType.INTEREST]
    TimeToBeat: Time to beat in hours
    
    We subtract your choice for interest from 5 to get a higher multiplier for lower
    number choices. We use log base 10 to normalize results after division. Imagine that 
    without log a 100h game would have a score 10 times lower than a 10h game. +1 is 
    there to avoid division by zero.
    """
    # TODO: Think of another formula that takes
    # the price of the game into account in case
    # the user doesn't have the game
    if "priority_score" not in df.columns:
        df["priority_score"] = ''

    review_score_label = get_letter_based_column_label(df, "review_score")
    interest_label = get_letter_based_column_label(df, "interest")
    gameplay_time_formula = get_gameplay_time_formula(df, row)
    return f'=({review_score_label}{row} * (5 - {interest_label}{row})) / LOG10({gameplay_time_formula} + 1)'   

def get_gameplay_time_formula(df: pd.DataFrame, row: int) -> str:
    """Gets SWITCH() excel formula to change TimeToBeat value according to gameplay_style"""
    main_story_label = get_letter_based_column_label(df, "main_story")
    main_extra_label = get_letter_based_column_label(df, "main_extra")
    completionist_label = get_letter_based_column_label(df, "completionist")
    gameplay_style_label = get_letter_based_column_label(df, "gameplay_style")
    return f'SWITCH({gameplay_style_label}{row}, "main_story", {main_story_label}{row}, "main_extra", {main_extra_label}{row}, "completionist", {completionist_label}{row}, 1)'

def get_game_image_url_formula(df: pd.DataFrame) -> str:
    return f'=IMAGE("{df["game_image_url"][len(df) - 1]}")'

def get_letter_based_column_label(df: pd.DataFrame, column_name: str) -> str:
    """
    Returns the letter-based label for a given column
    
    Examples:
    ```
        # Dataframe
        df = pd.DataFrame([
            {"name": "Game1", "main_story": 10.0, "main_extra": 15.0, "completionist": 20.0}
        ])
        # --------------------------------------------------------------------------
        print(get_letter_based_column_label(df, "name"))
        # Prints: A
        # --------------------------------------------------------------------------
        print(get_letter_based_column_label(df, "main_story"))
        # Prints: B
        # --------------------------------------------------------------------------
        print(get_letter_based_column_label(df, "completionist"))
        # Prints: D
    ```
    """
    return ALPHABET[df.columns.get_loc(column_name)]

def create_dropdown_column_for_gameplay_style(writer: pd.ExcelWriter, gameplay_style_index: int):
    worksheet = writer.sheets['Backlog']
    worksheet.data_validation(
        1, gameplay_style_index, 1, gameplay_style_index, # start_row, start_col, end_row, end_col
        {
            'validate': 'list',
            'source': ['main_story', 'main_extras', 'completionist'],
            'input_title': 'Choose style:',
            'input_message': 'Select your playstyle for the score calculation',
            'error_message': 'Please select a style from the list'
        }
    )

def turn_game_data_into_excel(game: GameObject):
    game_row = get_full_dataframe(game)
    with pd.ExcelWriter('data/backlog.xlsx', engine='xlsxwriter') as writer:
        # TODO: learn how to deal with alignment, height of cells and header
        game_row.to_excel(writer, index=False, sheet_name="Backlog")
        gameplay_style_index = game_row.columns.get_loc("gameplay_style")
        create_dropdown_column_for_gameplay_style(writer, gameplay_style_index)
