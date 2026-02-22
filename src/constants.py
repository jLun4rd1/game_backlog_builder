import string
from models import MessageType


# Constant that controls message mapping
MESSAGE_DICT = {
    MessageType.INTRO: "Tell me, what game would you like to add to your backlog?",
    MessageType.INTEREST: """
I found the game you wanted: {game_name}
How much do you want to play it right now? Please input a number from 1 to 4.

1 - Drop everything else; this is the next game I am booting up.
2 - This is in my active 'Next 3' list; I have a clear plan to start this soon.
3 - I'm interested, but I'm waiting for a specific mood or a gap in my schedule.
4 - I want to own it in my collection, but I have no plans to play it this year.
""",
    MessageType.GAMEPLAY_STYLE: """
How would you like to play {game_name}? Please input the respective number of your choice.

1 - I would like to play only the main_story.
2 - I would like to play the main_story and finish some extra content, too.
3 - I want to do everything this game has to offer. Going for a completionist run.
"""
}

# Excel constants
ALPHABET = string.ascii_uppercase
