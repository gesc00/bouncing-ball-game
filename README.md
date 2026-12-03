# Keep It Bouncing

A small paddle-and-ball game made with Python and pygame. Move the paddle to keep the ball in play. Each successful hit earns one point.

## Requirements

- Python 3.6 or newer
- pygame 2.0 or newer
- A desktop environment that can open a game window

No images, sound files, or other assets are needed.

## Setup

Save the game code as `bouncing_ball.py`, then open a terminal in that folder.

Install pygame:

```bash
python -m pip install "pygame>=2.0"
```

Run the game:

```bash
python bouncing_ball.py
```

If your system uses `python3`, replace `python` with `python3` in both commands.

## Controls

| Key | Action |
| --- | --- |
| Left arrow | Move the paddle left |
| Right arrow | Move the paddle right |
| Space | Restart after losing |
| Esc | Quit |

Hold an arrow key to keep moving. You can also quit by closing the window.

## How to play

The ball starts moving as soon as the game opens.

- Keep the paddle underneath the ball to bounce it upward.
- Each paddle hit adds one point to your score.
- The ball bounces off the side walls and ceiling.
- Hitting the ball near a paddle edge sends it farther sideways. Hitting near the middle sends it more directly upward.
- If the ball falls off the bottom of the window, the game ends.

Press Space after losing to reset the ball, center the paddle, and start again with zero points.

There are no levels or winning score—the goal is simply to keep the ball bouncing for as long as you can.

## Troubleshooting

### Python cannot find pygame

Install pygame using the same Python command you use to run the game:

```bash
python -m pip install "pygame>=2.0"
```

### Python cannot find the game file

Check that the file is named `bouncing_ball.py` and that your terminal is open in the folder containing it.

### The game cannot open a window

Some online Python runners and headless environments do not support graphical windows. Run the game in a desktop session with access to a display.

## Limitations

There is no pause button, sound, or saved high score. Closing the game does not save your progress.
