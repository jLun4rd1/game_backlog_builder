import os
import string
from models import MessageContentType, MessageType, Message


# Constant that controls message mapping
MESSAGE_DICT = {
    MessageContentType.INTRO:
        {
            MessageType.INPUT:
                Message(
                    header="Tell me, what would you like to do?",
                    options=[
                        "Add a game to the backlog",
                        "Exit the program"
                    ]
                ),
        },
    MessageContentType.ADD_GAME:
        {
            MessageType.INPUT:
                Message(
                    header="What game would you like to add to the backlog?"
                ),
            MessageType.SUCCESS:
                Message(
                    header="{game_name} successfully added to the backlog spreadsheet!"
                ),
        },
    MessageContentType.EDIT:
        {
            MessageType.OPTION:
                Message(
                    header="Edit the current backlog spreadsheet"
                ),
            MessageType.INPUT:
                Message(
                    header="What game would you like to edit?"
                ),
            MessageType.SUCCESS:
                Message(
                    header="{game_name} successfully edited!"
                )
        },
    MessageContentType.REMOVE:
        {
            MessageType.OPTION:
                Message(
                    header="Remove a game from the backlog"
                ),
            MessageType.INPUT:
                Message(
                    header="What game would you like to remove?"
                ),
            MessageType.SUCCESS:
                Message(
                    header="{game_name} successfully removed from the backlog spreadsheet!"
                ),
        },
    MessageContentType.INTEREST:
        {
            MessageType.INPUT:
                Message(
                    header="""
I found the game you wanted: {game_name}
How much do you want to play it right now? Please input a number from 1 to 4.
                    """,
                    type=MessageType.INPUT,
                    options=[
                        "Drop everything else; this is the next game I am booting up.",
                        "This is in my active 'Next 3' list; I have a clear plan to start this soon.",
                        "I'm interested, but I'm waiting for a specific mood or a gap in my schedule.",
                        "I want to own it in my collection, but I have no plans to play it this year."
                    ]
                )
        },
    MessageContentType.GAMEPLAY_STYLE:
        {
            MessageType.INPUT:
                Message(
                    header="How would you like to play {game_name}? Please input the respective number of your choice.",
                    options=[
                        "I would like to play only the main_story.",
                        "I would like to play the main_story and finish some extra content, too.",
                        "I want to do everything this game has to offer. Going for a completionist run."
                    ]
                ),
        },
    MessageContentType.DISPLAY:
        {
          MessageType.TEXT:
                Message(
                    header="Take a look at your backlog right now"
                ),
        },
    MessageContentType.EXIT:
        {
            MessageType.TEXT:
                Message(
                    header="Exiting the program..."
                )
        },
}

# Excel constants
ALPHABET = string.ascii_uppercase

# Input constants
MAX_OPTIONS_FOR_INTRO = 4

# DataFrame constants
COLUMNS_TO_DISPLAY = ["name", "review_score", "main_story", "main_extra", "completionist", "interest", "gameplay_style"]

# File Path Constants
SCRIPT_ABSOLUTE_PATH = os.path.dirname(os.path.abspath(__file__))
BACKLOG_FILE_RELATIVE_PATH = '../data/backlog.xlsx'
BACKLOG_FILE_PATH = os.path.join(SCRIPT_ABSOLUTE_PATH, BACKLOG_FILE_RELATIVE_PATH)
