"""
Tic Tac Toe | Greedy AI  (GUI)
Human = X (always starts), AI = O
AI algorithm: Greedy Best-First Search, f(n) = h(n)
"""
import heapq
import tkinter as tk

# ====================== Game logic (Greedy Best-First) ======================
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
         (0, 3, 6), (1, 4, 7), (2, 5, 8),
         (0, 4, 8), (2, 4, 6)]

# ترتيب الأفضلية عند تساوي h: المنتصف ثم الأركان ثم الأطراف
TIE_RANK = {4: 0, 0: 1, 2: 2, 6: 3, 8: 4, 1: 5, 3: 6, 5: 7, 7: 8}


def winner_line(board):
    """Return (player, line) if someone won, otherwise (None, None)."""
    for line in LINES:
        a, b, c = line
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a], line
    return None, None


def is_full(board):
    return " " not in board


def other(player):
    return "O" if player == "X" else "X"


def line_stats(board, player):
    opp = other(player)
    best_dist = 3
    potential = 0
    for line in LINES:
        cells = [board[i] for i in line]
        if opp in cells:
            continue
        count = cells.count(player)
        potential += count
        best_dist = min(best_dist, 3 - count)
    return best_dist, potential


def heuristic(board, me):
    """h(n): smaller is better, 0 = goal (win for `me`)."""
    opp = other(me)
    w, _ = winner_line(board)
    if w == me:
        return 0
    if w == opp:
        return 1000
    if is_full(board):
        return 50
    my_dist, my_pot = line_stats(board, me)
    opp_dist, opp_pot = line_stats(board, opp)
    h = 10 * my_dist + 3 * opp_pot - 3 * my_pot
    if opp_dist == 1:
        h += 100
    return h


def greedy_move(board, me):
    frontier = []
    visited = set()
    for i in range(9):
        if board[i] != " ":
            continue
        child = board[:]
        child[i] = me
        key = "".join(child)
        if key in visited:
            continue
        visited.add(key)
        heapq.heappush(frontier, (heuristic(child, me), TIE_RANK[i], i))
    if not frontier:
        return None
    return heapq.heappop(frontier)[2]


# ================================== GUI =====================================
BG = "#111427"
PANEL = "#1c2036"
CELL_BG = "#252d4a"
CELL_WIN = "#34406b"
PINK = "#ff5c93"
CYAN = "#3dd9e8"
PURPLE = "#7357e8"
PURPLE_HOVER = "#8a72f0"
WHITE = "#f4f5fa"
GRAY = "#9aa0b8"

CELL = 130
GAP = 15
STEP = CELL + GAP
BOARD_SIZE = 3 * CELL + 2 * GAP


class TicTacToeApp:
    def __init__(self, root):
        self.root = root
        root.title("Tic Tac Toe | Greedy AI")
        root.configure(bg=BG)
        root.geometry("520x860")
        root.resizable(False, False)

        tk.Label(root, text="TIC TAC TOE", font=("Arial", 32, "bold"),
                 fg=WHITE, bg=BG).pack(pady=(28, 4))
        tk.Label(root, text="CHALLENGE THE AI", font=("Arial", 13, "bold"),
                 fg=CYAN, bg=BG).pack(pady=(0, 14))

        algo = tk.Frame(root, bg=PANEL)
        algo.pack(padx=40, fill="x")
        tk.Label(algo, text="AI ALGORITHM  |  GREEDY BEST-FIRST SEARCH",
                 font=("Arial", 12, "bold"), fg=GRAY, bg=PANEL,
                 pady=14).pack()

        players = tk.Frame(root, bg=BG)
        players.pack(pady=18)
        tk.Label(players, text="X  YOU", font=("Arial", 15, "bold"),
                 fg=PINK, bg=BG).pack(side="left", padx=45)
        tk.Label(players, text="O  AI", font=("Arial", 15, "bold"),
                 fg=CYAN, bg=BG).pack(side="left", padx=45)

        self.status = tk.Label(root, text="YOUR TURN", font=("Arial", 16, "bold"),
                               fg=WHITE, bg=BG)
        self.status.pack(pady=(0, 14))

        self.canvas = tk.Canvas(root, width=BOARD_SIZE, height=BOARD_SIZE,
                                bg=BG, highlightthickness=0)
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.on_click)

        self.new_btn = tk.Label(root, text="NEW GAME", font=("Arial", 15, "bold"),
                                fg=WHITE, bg=PURPLE, width=14, pady=14,
                                cursor="hand2")
        self.new_btn.pack(pady=(28, 12))
        self.new_btn.bind("<Button-1>", lambda e: self.new_game())
        self.new_btn.bind("<Enter>", lambda e: self.new_btn.config(bg=PURPLE_HOVER))
        self.new_btn.bind("<Leave>", lambda e: self.new_btn.config(bg=PURPLE))

        tk.Label(root, text="POWERED BY GREEDY ALGORITHM", font=("Arial", 9, "bold"),
                 fg=GRAY, bg=BG).pack()

        self.new_game()

    # ---------------------------- game flow ---------------------------------
    def new_game(self):
        self.board = [" "] * 9
        self.game_over = False
        self.ai_busy = False
        self.win_line = ()
        self.status.config(text="YOUR TURN", fg=WHITE)
        self.draw()

    def on_click(self, event):
        if self.game_over or self.ai_busy:
            return
        col, row = event.x // STEP, event.y // STEP
        # تجاهل الضغط على الفراغات بين الخانات
        if col > 2 or row > 2 or event.x % STEP >= CELL or event.y % STEP >= CELL:
            return
        idx = row * 3 + col
        if self.board[idx] != " ":
            return

        self.board[idx] = "X"
        self.draw()
        if self.check_end():
            return

        self.ai_busy = True
        self.status.config(text="AI IS THINKING...", fg=CYAN)
        self.root.after(450, self.ai_turn)

    def ai_turn(self):
        if self.game_over:
            return
        move = greedy_move(self.board, "O")
        if move is not None:
            self.board[move] = "O"
        self.ai_busy = False
        self.draw()
        if not self.check_end():
            self.status.config(text="YOUR TURN", fg=WHITE)

    def check_end(self):
        w, line = winner_line(self.board)
        if w:
            self.win_line = line
            self.game_over = True
            if w == "X":
                self.status.config(text="YOU WIN!", fg=PINK)
            else:
                self.status.config(text="AI WINS!", fg=CYAN)
            self.draw()
            return True
        if is_full(self.board):
            self.game_over = True
            self.status.config(text="IT'S A DRAW!", fg=WHITE)
            return True
        return False

    # ----------------------------- drawing ----------------------------------
    def draw(self):
        c = self.canvas
        c.delete("all")
        for i in range(9):
            r, col = divmod(i, 3)
            x0, y0 = col * STEP, r * STEP
            fill = CELL_WIN if i in self.win_line else CELL_BG
            c.create_rectangle(x0, y0, x0 + CELL, y0 + CELL, fill=fill, outline=fill)
            if self.board[i] == "X":
                self.draw_x(x0, y0)
            elif self.board[i] == "O":
                self.draw_o(x0, y0)

    def draw_x(self, x0, y0):
        m = 32
        self.canvas.create_line(x0 + m, y0 + m, x0 + CELL - m, y0 + CELL - m,
                                fill=PINK, width=9, capstyle="round")
        self.canvas.create_line(x0 + CELL - m, y0 + m, x0 + m, y0 + CELL - m,
                                fill=PINK, width=9, capstyle="round")

    def draw_o(self, x0, y0):
        m = 30
        self.canvas.create_oval(x0 + m, y0 + m, x0 + CELL - m, y0 + CELL - m,
                                outline=CYAN, width=9)


def main():
    root = tk.Tk()
    TicTacToeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
