from collections import namedtuple

from src.types.ball import Ball
from src.types.paddle import Paddle
from src.types.player import Player

GameState = namedtuple(
    "GameState",
    [
        "status",
        "ball_x",
        "ball_y",
        "ball_dx",
        "ball_dy",
        "ball_radius",
        "left_paddle_x",
        "left_paddle_y",
        "left_paddle_width",
        "left_paddle_height",
        "right_paddle_x",
        "right_paddle_y",
        "right_paddle_width",
        "right_paddle_height",
        "left_player_id",
        "left_player_name",
        "left_player_score",
        "right_player_id",
        "right_player_name",
        "right_player_score",
        "screen_width",
        "screen_height",
    ],
)


GameStatus = namedtuple("GameStatus", ["playing", "paused", "game_over", "reset"])(
    playing="playing", paused="paused", game_over="game_over", reset="reset"
)
