from typing import Tuple
from src.types.ball import Ball
from src.types.paddle import Paddle
from src.types.player import Player
from src.types.game_state import GameState, GameStatus
from src.config.settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    PADDLE_WIDTH,
    PADDLE_HEIGHT,
    BALL_RADIUS,
    WINNING_SCORE,
    PADDLE_SPEED,
)


class Game:
    def __init__(self):
        self._left_player = Player(id=1, name="Player 1", score=0)
        self._right_player = Player(id=2, name="Player 2", score=0)
        self._left_paddle = Paddle(
            x=2,
            y=SCREEN_HEIGHT // 2 - PADDLE_HEIGHT // 2,
            width=PADDLE_WIDTH,
            height=PADDLE_HEIGHT,
        )
        self._right_paddle = Paddle(
            x=SCREEN_WIDTH - PADDLE_WIDTH - 2,
            y=SCREEN_HEIGHT // 2 - PADDLE_HEIGHT // 2,
            width=PADDLE_WIDTH,
            height=PADDLE_HEIGHT,
        )
        self._ball = Ball(x=SCREEN_WIDTH // 2, y=SCREEN_HEIGHT // 2, dx=1, dy=1, radius=BALL_RADIUS)
        self._status = "playing"

    def update(self) -> None:
        if self._status not in ("playing",):
            return

        new_x = self._ball.x + self._ball.dx
        new_y = self._ball.y + self._ball.dy

        if new_y <= 0 or new_y >= SCREEN_HEIGHT - BALL_RADIUS:
            self._ball = self._ball._replace(dy=-self._ball.dy)

        if (
            new_x <= self._left_paddle.x + PADDLE_WIDTH
            and self._left_paddle.y <= new_y <= self._left_paddle.y + PADDLE_HEIGHT
        ):
            self._ball = self._ball._replace(dx=abs(self._ball.dx))

        if (
            new_x >= self._right_paddle.x - BALL_RADIUS
            and self._right_paddle.y <= new_y <= self._right_paddle.y + PADDLE_HEIGHT
        ):
            self._ball = self._ball._replace(dx=-abs(self._ball.dx))

        if new_x <= 0:
            self._right_player = self._right_player._replace(score=self._right_player.score + 1)
            self.reset_ball()

        elif new_x >= SCREEN_WIDTH:
            self._left_player = self._left_player._replace(score=self._left_player.score + 1)
            self.reset_ball()

        else:
            self._ball = self._ball._replace(x=new_x, y=new_y)

        if self._left_player.score >= WINNING_SCORE or self._right_player.score >= WINNING_SCORE:
            self._status = GameStatus.GAME_OVER

    def reset_ball(self) -> None:
        self._ball = Ball(
            x=SCREEN_WIDTH // 2,
            y=SCREEN_HEIGHT // 2,
            dx=1 if self._ball.dx > 0 else -1,
            dy=1 if self._ball.dy > 0 else -1,
            radius=BALL_RADIUS,
        )

    def move_paddle(self, player_id: int, direction: str) -> None:
        if direction == "up":
            if player_id == 1:
                self._left_paddle = self._left_paddle._replace(
                    y=max(0, self._left_paddle.y - PADDLE_SPEED)
                )
            else:
                self._right_paddle = self._right_paddle._replace(
                    y=max(0, self._right_paddle.y - PADDLE_SPEED)
                )
        elif direction == "down":
            if player_id == 1:
                self._left_paddle = self._left_paddle._replace(
                    y=min(SCREEN_HEIGHT - PADDLE_HEIGHT, self._left_paddle.y + PADDLE_SPEED)
                )
            else:
                self._right_paddle = self._right_paddle._replace(
                    y=min(SCREEN_HEIGHT - PADDLE_HEIGHT, self._right_paddle.y + PADDLE_SPEED)
                )

    def get_state(self) -> Tuple:
        return (
            self._status.value,
            self._ball.x,
            self._ball.y,
            self._ball.dx,
            self._ball.dy,
            self._ball.radius,
            self._left_paddle.x,
            self._left_paddle.y,
            self._left_paddle.width,
            self._left_paddle.height,
            self._right_paddle.x,
            self._right_paddle.y,
            self._right_paddle.width,
            self._right_paddle.height,
            self._left_player.id,
            self._left_player.name,
            self._left_player.score,
            self._right_player.id,
            self._right_player.name,
            self._right_player.score,
            SCREEN_WIDTH,
            SCREEN_HEIGHT,
        )
