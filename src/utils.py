def clean_string(text_string: str) -> str:
    return text_string.strip()

def format_message(input_string: str) -> str:
    print(40 * '-')
    return input(input_string + '\n\n')
