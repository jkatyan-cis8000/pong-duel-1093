import curses
from typing import Any

from src.types import GameState


class TerminalUI:
    """CLI interface for rendering game state and handling input."""

    def __init__(self) -> None:
        self._stdscr: Any = None
        self._messages: list[str] = []

    def _init_curses(self) -> None:
        """Initialize curses mode."""
        self._stdscr = curses.initscr()
        curses.cbreak()
        curses.noecho()
        self._stdscr.keypad(True)
        curses.curs_set(0)
        self._stdscr.nodelay(True)

    def _cleanup_curses(self) -> None:
        """Restore terminal state."""
        if self._stdscr:
            curses.nocbreak()
            self._stdscr.keypad(False)
            curses.echo()
            curses.endwin()

    def render(self, state: GameState) -> None:
        """Draw game state to console."""
        if not self._stdscr:
            self._init_curses()

        self._stdscr.clear()

        height, width = self._stdscr.getmaxyx()

        if height < 24 or width < 80:
            self._stdscr.addstr(0, 0, "Terminal too small", curses.A_BOLD)
            self._stdscr.refresh()
            return

        scores = f"Player 1: {state.left_player.score}   Player 2: {state.right_player.score}"
        self._stdscr.addstr(0, (width - len(scores)) // 2, scores, curses.A_BOLD)

        self._draw_paddle(state.left_paddle, 1)
        self._draw_paddle(state.right_paddle, 1)
        self._draw_ball(state.ball)

        self._draw_messages(height, width)

        self._stdscr.refresh()

    def _draw_paddle(self, paddle, top_offset: int) -> None:
        """Draw a paddle using | characters."""
        x = int(paddle.x)
        y = int(paddle.y)
        height = int(paddle.height)

        for i in range(height):
            pos_y = top_offset + i
            if 0 <= pos_y < self._stdscr.getmaxyx()[0]:
                try:
                    self._stdscr.addstr(pos_y, x, "|")
                except curses.error:
                    pass

    def _draw_ball(self, ball) -> None:
        """Draw the ball with O character."""
        x = int(ball.x)
        y = int(ball.y)
        try:
            self._stdscr.addstr(y, x, "O")
        except curses.error:
            pass

    def _draw_messages(self, height: int, width: int) -> None:
        """Draw overlay messages."""
        for i, msg in enumerate(self._messages):
            y = height - len(self._messages) + i
            if 0 <= y < height:
                try:
                    self._stdscr.addstr(y, (width - len(msg)) // 2, msg)
                except curses.error:
                    pass

    def handle_input(self) -> str:
        """Process keyboard input, return action."""
        if not self._stdscr:
            return "none"

        try:
            key = self._stdscr.getch()
        except curses.error:
            return "none"

        if key == -1:
            return "none"

        char = chr(key).lower() if key < 256 else ""

        if char == "q":
            return "quit"
        elif char == "p":
            return "pause"
        elif char == "r":
            return "reset"
        elif char == "w":
            return "move_up"
        elif char == "s":
            return "move_down"
        elif char == "i":
            return "move_up"
        elif char == "k":
            return "move_down"

        return "none"

    def show_message(self, msg: str) -> None:
        """Display message overlay."""
        self._messages.append(msg)
        if len(self._messages) > 5:
            self._messages.pop(0)

    def cleanup(self) -> None:
        """Clean up resources."""
        self._cleanup_curses()
