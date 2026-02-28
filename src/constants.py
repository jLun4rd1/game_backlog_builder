import string
from models import MessageType, InputMessage


# Constant that controls message mapping
MESSAGE_DICT = {
    MessageType.INTRO:
        InputMessage(
            header="Tell me, what would you like to do?",
            options=[
                "Add a game to the backlog",
                "Exit the program"
            ]
        ),
    MessageType.ADD_GAME:
        InputMessage(
            header="What game would you like to add to the backlog?"
        ),
    MessageType.SUCCESS:
        InputMessage(
            header="{game_name} successfully added to the backlog spreadsheet!"
        ),
    MessageType.EDIT:
        InputMessage(
            header="Edit the current backlog spreadsheet"
        ),
    MessageType.REMOVE:
        InputMessage(
            header="Remove a game from the backlog"
        ),
    MessageType.INTEREST:
        InputMessage(
            header="""
I found the game you wanted: {game_name}
How much do you want to play it right now? Please input a number from 1 to 4.
            """,
            options=[
                "Drop everything else; this is the next game I am booting up.",
                "This is in my active 'Next 3' list; I have a clear plan to start this soon.",
                "I'm interested, but I'm waiting for a specific mood or a gap in my schedule.",
                "I want to own it in my collection, but I have no plans to play it this year."
            ]
        ),
    MessageType.GAMEPLAY_STYLE:
        InputMessage(
            header="How would you like to play {game_name}? Please input the respective number of your choice.",
            options=[
                "I would like to play only the main_story.",
                "I would like to play the main_story and finish some extra content, too.",
                "I want to do everything this game has to offer. Going for a completionist run."
            ]
        ),
    MessageType.EXIT:
        InputMessage(
            header="Exiting the program..."
        ),
}

# Excel constants
ALPHABET = string.ascii_uppercase
MAX_OPTIONS_FOR_INTRO = 4
