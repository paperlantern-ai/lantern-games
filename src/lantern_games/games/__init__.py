"""Game registry for lantern-games."""

from lantern_games.games import treasure_hunt

GAME_REGISTRY = {
    "treasure-hunt": {
        "description": "Find buried treasure on an 8x8 grid",
        "entry": treasure_hunt.main,
    },
}
