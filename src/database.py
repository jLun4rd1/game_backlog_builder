import openpyxl
import pandas as pd
from constants import BACKLOG_FILE_PATH
from models import GameObject, GameplayStyle
from utils import extract_formula_from_openpyxl
from excel_logic import get_game_image_url_formula, get_priority_score_formula
from processor import get_user_interest, get_user_gameplay_style


def get_current_row_dataframe(game: GameObject, last_row: int) -> pd.DataFrame:
    df = pd.DataFrame([game.model_dump(exclude="gameplay_style_code")])
    row = last_row + 2 # Length of previous DataFrame + Header Index + Current Index
    df["gameplay_style"] = game.gameplay_style_string
    df["game_image_url"] = get_game_image_url_formula(df)
    df["priority_score"] = get_priority_score_formula(df, row)
    return df

def create_dropdown_column_for_gameplay_style(writer: pd.ExcelWriter, gameplay_style_index: int, last_row: int):
    worksheet = writer.sheets['Backlog']
    worksheet.data_validation(
        1, gameplay_style_index, last_row + 1, gameplay_style_index, # start_row, start_col, end_row, end_col
        {
            'validate': 'list',
            'source': ['main_story', 'main_extra', 'completionist'],
            'input_title': 'Choose style:',
            'input_message': 'Select your playstyle for the score calculation',
            'error_message': 'Please select a style from the list'
        }
    )

def get_previous_df() -> pd.DataFrame:
    try:
        # TODO: implement os.abspath()
        wb = openpyxl.load_workbook(BACKLOG_FILE_PATH, data_only=False)
        sheet = wb.active
        data = list(sheet.values)
        df = pd.DataFrame(data[1:], columns=data[0])
        df["priority_score"] = df["priority_score"].apply(extract_formula_from_openpyxl).str.replace("_xlfn.", "")
    except FileNotFoundError:
        # TODO: Think of a way to log errors gracefully
        df = pd.DataFrame()
    return df

def save_df_as_excel(df: pd.DataFrame, len_previous_df: int):
    with pd.ExcelWriter(BACKLOG_FILE_PATH, engine='xlsxwriter') as writer:
        # TODO: learn how to deal with alignment, height of cells and header
        df.to_excel(writer, index=False, sheet_name="Backlog")
        gameplay_style_index = df.columns.get_loc("gameplay_style")
        create_dropdown_column_for_gameplay_style(writer, gameplay_style_index, len_previous_df)

def add_game_to_backlog(game: GameObject, previous_df: pd.DataFrame):
    previous_df_length = len(previous_df)
    game_row = get_current_row_dataframe(game, previous_df_length)
    full_df = pd.concat([previous_df, game_row], ignore_index=True)
    save_df_as_excel(full_df, previous_df_length)

def change_priority_column(df: pd.DataFrame, base_index: int):
    df.loc[base_index:, 'priority_score'] = df.loc[base_index:, 'priority_score'].str.replace(
        r"(?<=[A-Z])\d+", 
        lambda m: str(int(m.group(0)) - 1), 
        regex=True
    )

def remove_game_from_backlog(previous_df: pd.DataFrame, index: int):
    if index < len(previous_df):
        change_priority_column(previous_df, index)

    previous_df.drop([index], inplace=True)
    # Length has to be corrected after dropping a row
    save_df_as_excel(previous_df, len(previous_df) - 1)

def edit_game_in_backlog(previous_df: pd.DataFrame, index: int):
    game = GameObject(**previous_df.iloc[index])
    interest = get_user_interest(game.name)
    previous_df.loc[index, "interest"] = interest

    gameplay_style = get_user_gameplay_style(game.name)
    game.gameplay_style_code = GameplayStyle(int(gameplay_style))
    previous_df.loc[index, "gameplay_style"] = game.gameplay_style_string
    save_df_as_excel(previous_df, len(previous_df))
