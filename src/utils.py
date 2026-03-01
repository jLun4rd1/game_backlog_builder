import pandas as pd
from tabulate import tabulate
from openpyxl.worksheet.formula import ArrayFormula
from constants import MESSAGE_DICT, MessageContentType, MessageType


def format_message(input_string: str) -> str:
    print(40 * '-')
    return input_string + '\n\n'

def extract_formula_from_openpyxl(value):
    if isinstance(value, ArrayFormula):
        return f"{value.text}"
    return value

def is_valid_digit(user_input: str, n_options: int):
    return user_input.isdigit() and 0 <= int(user_input) <= n_options

def display_dataframe(df: pd.DataFrame):
    display = MESSAGE_DICT[MessageContentType.DISPLAY][MessageType.TEXT]
    print(format_message(display.message))
    print(tabulate(df, headers='keys', tablefmt='psql', showindex=False))
