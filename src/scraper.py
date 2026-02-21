from howlongtobeatpy import HowLongToBeat
from models import GameObject


def search_for_game(game: str) -> GameObject | None:
    """Searches for a user's game input"""
    results = HowLongToBeat().search(game)
    if results is not None and len(results) > 0:
        best_match = max(results, key=lambda element: element.similarity)
        return GameObject(
            name=best_match.game_name,
            game_type=best_match.game_type,
            game_image_url=best_match.game_image_url,
            review_score=best_match.review_score,
            profile_platforms=best_match.profile_platforms,
            main_story=best_match.main_story,
            main_extra=best_match.main_extra,
            completionist=best_match.completionist,
            all_styles=best_match.all_styles
        )
    # TODO: Classify exceptions with an Enum
    # Couldn't find game -> MISSING_GAME
    raise Exception("Couldn't find the game")
