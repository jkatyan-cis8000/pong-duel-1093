import time
from src.types.game_state import GameStatus
from src.service.game import Game
from src.ui.terminal import TerminalUI


def run_game() -> None:
    game = Game()
    ui = TerminalUI()

    while game.get_state()[0] != GameStatus.GAME_OVER.value:
        ui.render(game.get_state())
        action = ui.handle_input()

        if action == "quit":
            break
        elif action == "pause":
            game._status = GameStatus.PAUSED
        elif action == "reset":
            game = Game()
        elif action == "move_up":
            game.move_paddle(1, "up")
            game.move_paddle(2, "up")
        elif action == "move_down":
            game.move_paddle(1, "down")
            game.move_paddle(2, "down")

        if game.get_state()[0] != GameStatus.PAUSED.value:
            game.update()

        time.sleep(0.1)

    ui.show_message("Game Over!")
    ui.render(game.get_state())
