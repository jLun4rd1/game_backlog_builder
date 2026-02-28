from openpyxl.worksheet.formula import ArrayFormula


def clean_string(text_string: str) -> str:
    return text_string.strip()

def format_message(input_string: str) -> str:
    print(40 * '-')
    return input(input_string + '\n\n')

def extract_formula_from_openpyxl(value):
    if isinstance(value, ArrayFormula):
        return f"{value.text}"
    return value

def is_valid_digit(user_input: str, n_options: int):
    return user_input.isdigit() and 0 <= int(user_input) <= n_options
