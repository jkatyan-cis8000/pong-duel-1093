# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

- src/types/__init__.py: Type definitions for Ball, Paddle, Player, GameStatus
- src/types/ball.py: Ball entity with position and velocity
- src/types/paddle.py: Paddle entity with position and dimensions
- src/types/player.py: Player entity with score tracking
- src/config/__init__.py: Game configuration constants
- src/config/settings.py: Screen dimensions, paddle size, ball speed, winning score
- src/service/__init__.py: Game service exports
- src/service/game.py: Core game logic (collision, scoring, ball reset)
- src/ui/__init__.py: UI module exports
- src/ui/terminal.py: CLI rendering and keyboard input handling
- src/runtime/__init__.py: Application entry point
- src/runtime/main.py: Game loop orchestration, event handling

## Interfaces

### Types (src/types/)
- Ball: x (float), y (float), dx (float), dy (float), radius (float)
- Paddle: x (float), y (float), width (float), height (float)
- Player: id (int), name (str), score (int)
- GameStatus: playing, paused, game_over, reset

### Service (src/service/game.py)
- Game: Class with methods:
  - update(): Move ball, check collisions, update score
  - reset_ball(): Reset ball to center with random direction
  - move_paddle(player_id, direction): Move paddle up/down
  - get_state(): Return current game state tuple

### UI (src/ui/terminal.py)
- TerminalUI: Class with methods:
  - render(state): Draw game state to console
  - handle_input(): Process keyboard input, return action
  - show_message(msg): Display message overlay

## Shared Data Structures

```python
# Ball configuration
Ball = NamedTuple("Ball", [
    ("x", float),
    ("y", float),
    ("dx", float),
    ("dy", float),
    ("radius", float)
])

# Paddle configuration
Paddle = NamedTuple("Paddle", [
    ("x", float),
    ("y", float),
    ("width", float),
    ("height", float)
])

# Player configuration
Player = NamedTuple("Player", [
    ("id", int),
    ("name", str),
    ("score", int)
])

# Game state (immutable)
GameState = NamedTuple("GameState", [
    ("status", GameStatus),
    ("ball", Ball),
    ("left_paddle", Paddle),
    ("right_paddle", Paddle),
    ("left_player", Player),
    ("right_player", Player),
    ("width", int),
    ("height", int)
])

# Actions from UI
Action = Literal["quit", "pause", "reset", "move_up", "move_down", None]
```

## External Dependencies

- `curses`: Standard library - terminal UI rendering and keyboard input
- `time`: Standard library - frame timing control
