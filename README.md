# Who's That Pokemon? 🎮

A terminal-based guessing game where you identify Pokemon from their silhouette images.

## How It Works

1. A silhouette image of a random Pokemon opens on your screen
2. Guess the Pokemon's name letter by letter, or type the full name
3. You have **5 lives** — wrong guesses cost a life
4. After the game ends, the reveal image is shown for 4 seconds
5. You can then choose to play again with a different Pokemon

## Requirements

- Python 3
- Pillow (auto-installed on first run)

## Setup

```bash
git clone https://github.com/MELLOWBRICKS/Whos-that-pokemon-game.git
cd Whos-that-pokemon-game
python game.py
```

## Adding More Pokemon

Just drop two images into the `Images/` folder:
- `<name>.png` — the silhouette/hidden image
- `<name>show.png` — the reveal image

The game picks them up automatically. No code changes needed.
