

from tkinter import *
from tkinter import ttk
import random, math

# ---------------- AI Logic ---------------- #
def computer_move():
    global player, difficulty
    if player == players[1] and check_winner() == False:
        move = None

        if difficulty == "Low":
            empty = [(r, c) for r in range(3) for c in range(3) if game_btns[r][c]['text'] == ""]
            move = random.choice(empty) if empty else None

        elif difficulty == "Medium":
            best_score = -math.inf
            for row in range(3):
                for col in range(3):
                    if game_btns[row][col]['text'] == "":
                        game_btns[row][col]['text'] = players[1]
                        score = minimax(False, -math.inf, math.inf, depth=2)
                        game_btns[row][col]['text'] = ""
                        if score > best_score:
                            best_score = score
                            move = (row, col)

        elif difficulty == "High":
            best_score = -math.inf
            for row in range(3):
                for col in range(3):
                    if game_btns[row][col]['text'] == "":
                        game_btns[row][col]['text'] = players[1]
                        score = minimax(False, -math.inf, math.inf)
                        game_btns[row][col]['text'] = ""
                        if score > best_score:
                            best_score = score
                            move = (row, col)

        if move:
            game_btns[move[0]][move[1]]['text'] = players[1]

        if check_winner() == False:
            player = players[0]
            label.config(text=(players[0] + " turn"))
        elif check_winner() == True:
            label.config(text=("Computer wins!"))
        elif check_winner() == 'tie':
            label.config(text=("Tie, No Winner!"))


def minimax(is_maximizing, alpha, beta, depth=None):
    result = evaluate_board()
    if result is not None:
        return result

    if depth == 0:  # cutoff for Medium
        return 0

    if is_maximizing:
        best_score = -math.inf
        for row in range(3):
            for col in range(3):
                if game_btns[row][col]['text'] == "":
                    game_btns[row][col]['text'] = players[1]
                    score = minimax(False, alpha, beta, None if depth is None else depth-1)
                    game_btns[row][col]['text'] = ""
                    best_score = max(score, best_score)
                    alpha = max(alpha, score)
                    if beta <= alpha:
                        break
        return best_score
    else:
        best_score = math.inf
        for row in range(3):
            for col in range(3):
                if game_btns[row][col]['text'] == "":
                    game_btns[row][col]['text'] = players[0]
                    score = minimax(True, alpha, beta, None if depth is None else depth-1)
                    game_btns[row][col]['text'] = ""
                    best_score = min(score, best_score)
                    beta = min(beta, score)
                    if beta <= alpha:
                        break
        return best_score


def evaluate_board():
    # Check winner
    for row in range(3):
        if game_btns[row][0]['text'] == game_btns[row][1]['text'] == game_btns[row][2]['text'] != "":
            return 1 if game_btns[row][0]['text'] == players[1] else -1
    for col in range(3):
        if game_btns[0][col]['text'] == game_btns[1][col]['text'] == game_btns[2][col]['text'] != "":
            return 1 if game_btns[0][col]['text'] == players[1] else -1
    if game_btns[0][0]['text'] == game_btns[1][1]['text'] == game_btns[2][2]['text'] != "":
        return 1 if game_btns[0][0]['text'] == players[1] else -1
    if game_btns[0][2]['text'] == game_btns[1][1]['text'] == game_btns[2][0]['text'] != "":
        return 1 if game_btns[0][2]['text'] == players[1] else -1

    empty = any(game_btns[r][c]['text'] == "" for r in range(3) for c in range(3))
    if not empty:
        return 0
    return None


def check_winner():
    for row in range(3):
        if game_btns[row][0]['text'] == game_btns[row][1]['text'] == game_btns[row][2]['text'] != "":
            for c in range(3): game_btns[row][c].config(bg="cyan")
            return True
    for col in range(3):
        if game_btns[0][col]['text'] == game_btns[1][col]['text'] == game_btns[2][col]['text'] != "":
            for r in range(3): game_btns[r][col].config(bg="cyan")
            return True
    if game_btns[0][0]['text'] == game_btns[1][1]['text'] == game_btns[2][2]['text'] != "":
        for i in range(3): game_btns[i][i].config(bg="cyan")
        return True
    if game_btns[0][2]['text'] == game_btns[1][1]['text'] == game_btns[2][0]['text'] != "":
        for i in range(3): game_btns[i][2-i].config(bg="cyan")
        return True

    if not any(game_btns[r][c]['text'] == "" for r in range(3) for c in range(3)):
        for r in range(3):
            for c in range(3):
                game_btns[r][c].config(bg="red")
        return 'tie'
    return False


# ---------------- Game Logic ---------------- #
def next_turn(row, col):
    global player
    if game_btns[row][col]['text'] == "" and check_winner() == False:
        if player == players[0]:
            game_btns[row][col]['text'] = player

            if check_winner() == False:
                player = players[1]
                label.config(text="Computer thinking...")
                window.after(500, computer_move)
            elif check_winner() == True:
                label.config(text=(players[0] + " wins!"))
            elif check_winner() == 'tie':
                label.config(text=("Tie, No Winner!"))


def start_new_game():
    global player
    player = players[0]
    label.config(text=(player + " turn"))
    for row in range(3):
        for col in range(3):
            game_btns[row][col].config(text="", bg="#F0F0F0")


# ---------------- Screens ---------------- #
def show_game(level):
    global difficulty, game_btns, label, restart_btn, back_btn, btns_frame
    difficulty = level
    for widget in window.winfo_children():
        widget.destroy()

    label = Label(text=(player + " turn"), font=('consolas', 30))
    label.pack(side="top")

    top_frame = Frame(window)
    top_frame.pack(side="top")

    restart_btn = Button(top_frame, text="Restart", font=('consolas', 15), command=start_new_game)
    restart_btn.pack(side="left", padx=10)

    back_btn = Button(top_frame, text="Back", font=('consolas', 15), command=show_menu)
    back_btn.pack(side="left", padx=10)

    btns_frame = Frame(window)
    btns_frame.pack()

    for row in range(3):
        for col in range(3):
            game_btns[row][col] = Button(btns_frame, text="", font=('consolas', 50), width=4, height=1,
                                         command=lambda row=row, col=col: next_turn(row, col))
            game_btns[row][col].grid(row=row, column=col)

    # حقوق الطبع
    Label(window, text="© Eng. Yassa Hanna | Cyber Security Engineer | Copyright 2025",
          font=("consolas", 10), fg="gray").pack(side="bottom", pady=5)


def show_menu():
    global player
    for widget in window.winfo_children():
        widget.destroy()
    player = players[0]

    Label(window, text="Select Difficulty", font=("consolas", 30)).pack(pady=20)
    Button(window, text="Low", font=("consolas", 20), command=lambda: show_game("Low")).pack(pady=10)
    Button(window, text="Medium", font=("consolas", 20), command=lambda: show_game("Medium")).pack(pady=10)
    Button(window, text="High", font=("consolas", 20), command=lambda: show_game("High")).pack(pady=10)

    # حقوق الطبع
    Label(window, text="© Eng. Yassa Hanna | Cyber Security Engineer | Copyright 2025",
          font=("consolas", 10), fg="gray").pack(side="bottom", pady=5)


def show_loading():
    for widget in window.winfo_children():
        widget.destroy()

    Label(window, text="جار التحميل...", font=("consolas", 25)).pack(pady=20)

    progress = ttk.Progressbar(window, orient="horizontal", length=300, mode="determinate")
    progress.pack(pady=20)

    def fill_bar():
        for i in range(101):
            progress["value"] = i
            window.update_idletasks()
            window.after(30)
        show_menu()

    window.after(500, fill_bar)

    # حقوق الطبع
    Label(window, text="© Eng. Yassa Hanna | Cyber Security Engineer | Copyright 2025",
          font=("consolas", 10), fg="gray").pack(side="bottom", pady=5)


# ---------------- Main ---------------- #
window = Tk()
window.title("Tic Tac Toe with Levels")
window.geometry("450x550")

players = ["X", "O"]
player = players[0]
difficulty = "Medium"
game_btns = [[0,0,0],[0,0,0],[0,0,0]]

show_loading()
window.mainloop()


























































































from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.gridlayout import GridLayout
from kivy.uix.boxlayout import BoxLayout
import random, math

# ---------------- AI Logic ---------------- #
def minimax(board, depth, is_maximizing, ai_player, human_player):
    winner = check_winner(board)
    if winner == ai_player:
        return 1
    elif winner == human_player:
        return -1
    elif winner == "Draw":
        return 0

    if is_maximizing:
        best_score = -math.inf
        for r in range(3):
            for c in range(3):
                if board[r][c] == "":
                    board[r][c] = ai_player
                    score = minimax(board, depth + 1, False, ai_player, human_player)
                    board[r][c] = ""
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for r in range(3):
            for c in range(3):
                if board[r][c] == "":
                    board[r][c] = human_player
                    score = minimax(board, depth + 1, True, ai_player, human_player)
                    board[r][c] = ""
                    best_score = min(score, best_score)
        return best_score

def check_winner(board):
    # Check rows and cols
    for i in range(3):
        if board[i][0] != "" and board[i][0] == board[i][1] == board[i][2]:
            return board[i][0]
        if board[0][i] != "" and board[0][i] == board[1][i] == board[2][i]:
            return board[0][i]
    # Check diagonals
    if board[0][0] != "" and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]
    if board[0][2] != "" and board[0][2] == board[1][1] == board[2][0]:
        return board[0][2]
    # Check draw
    for row in board:
        for cell in row:
            if cell == "":
                return None
    return "Draw"

# ---------------- Screens ---------------- #
class MenuScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation="vertical", spacing=10, padding=20)
        layout.add_widget(Label(text="Tic-Tac-Toe", font_size=40))
        layout.add_widget(Button(text="Easy", font_size=30, on_release=lambda x: self.start_game("Low")))
        layout.add_widget(Button(text="Medium", font_size=30, on_release=lambda x: self.start_game("Medium")))
        layout.add_widget(Button(text="Hard", font_size=30, on_release=lambda x: self.start_game("High")))
        self.add_widget(layout)

    def start_game(self, difficulty):
        self.manager.get_screen("game").set_difficulty(difficulty)
        self.manager.current = "game"

class GameScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.difficulty = "Low"
        self.board = [[""]*3 for _ in range(3)]
        self.current_player = "X"
        self.ai_player = "O"
        self.human_player = "X"

        root = BoxLayout(orientation="vertical", spacing=10, padding=10)
        self.info_label = Label(text="Your turn!", font_size=25, size_hint=(1,0.2))
        root.add_widget(self.info_label)

        self.grid = GridLayout(cols=3, rows=3, spacing=5, size_hint=(1,0.7))
        self.buttons = []
        for r in range(3):
            row = []
            for c in range(3):
                btn = Button(text="", font_size=50, on_release=lambda b, r=r, c=c: self.make_move(r, c))
                self.grid.add_widget(btn)
                row.append(btn)
            self.buttons.append(row)
        root.add_widget(self.grid)

        controls = BoxLayout(size_hint=(1,0.1))
        controls.add_widget(Button(text="Restart", on_release=lambda x: self.reset_board()))
        controls.add_widget(Button(text="Back", on_release=lambda x: self.go_back()))
        root.add_widget(controls)

        self.add_widget(root)

    def set_difficulty(self, difficulty):
        self.difficulty = difficulty
        self.reset_board()

    def reset_board(self):
        self.board = [[""]*3 for _ in range(3)]
        self.current_player = "X"
        self.update_buttons()
        self.info_label.text = "Your turn!"

    def go_back(self):
        self.manager.current = "menu"

    def update_buttons(self):
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].text = self.board[r][c]

    def make_move(self, r, c):
        if self.board[r][c] == "" and self.current_player == self.human_player:
            self.board[r][c] = self.human_player
            self.update_buttons()
            winner = check_winner(self.board)
            if winner:
                self.end_game(winner)
            else:
                self.current_player = self.ai_player
                self.ai_move()

    def ai_move(self):
        if self.difficulty == "Low":
            self.random_move()
        elif self.difficulty == "Medium":
            if random.random() < 0.5:
                self.random_move()
            else:
                self.best_move()
        else:
            self.best_move()

        self.update_buttons()
        winner = check_winner(self.board)
        if winner:
            self.end_game(winner)
        else:
            self.current_player = self.human_player
            self.info_label.text = "Your turn!"

    def random_move(self):
        empty = [(r,c) for r in range(3) for c in range(3) if self.board[r][c] == ""]
        if empty:
            r,c = random.choice(empty)
            self.board[r][c] = self.ai_player

    def best_move(self):
        best_score = -math.inf
        move = None
        for r in range(3):
            for c in range(3):
                if self.board[r][c] == "":
                    self.board[r][c] = self.ai_player
                    score = minimax(self.board, 0, False, self.ai_player, self.human_player)
                    self.board[r][c] = ""
                    if score > best_score:
                        best_score = score
                        move = (r, c)
        if move:
            self.board[move[0]][move[1]] = self.ai_player

    def end_game(self, winner):
        if winner == "Draw":
            self.info_label.text = "It's a draw!"
        else:
            self.info_label.text = f"{winner} wins!"

# ---------------- App ---------------- #
class TicTacToeApp(App):
    def build(self):
        sm = ScreenManager(transition=FadeTransition())
        sm.add_widget(MenuScreen(name="menu"))
        sm.add_widget(GameScreen(name="game"))
        return sm

if __name__ == "__main__":
    TicTacToeApp().run()
