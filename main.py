import random
from pyscript import document

THEME = {
    0: "",
    2: "☁️ Dust",
    4: "🪨 Rock"
}

# 4x4 grid matrix
board = [[0]*4 for _ in range(4)]

def spawn_tile():
    empty = [(r, c) for r in range(4) for c in range(4) if board[r][c] == 0]
    if empty:
        r, c = random.choice(empty)
        board[r][c] = 2 if random.random() < 0.9 else 4

def render_board():
    for r in range(4):
        for c in range(4):
            value = board[r][c]
            text = THEME.get(value, "")

            
            tile_id = f"tile-{r}-{c}"
            tile_element = document.getElementById(tile_id)
            
            if tile_element:
                tile_element.innerText = text

                if value == 2:
                    tile_element.className = "tile tile-dust"
                elif value == 4:
                    tile_element.className = "tile tile-rock"
                else:
                    tile_element.className = "tile"

# Run the game setup at the top level
spawn_tile()
spawn_tile()
render_board()
