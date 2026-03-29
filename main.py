import copy
import threading
import tkinter as tk
from tkinter import messagebox, ttk

from chess_ai import ChessAI
from chess_engine import ChessBoard
from config import config


class ChessGameGUI:
    CELL_SIZE = 60
    BOARD_MARGIN = 30
    PIECE_RADIUS = 25

    def __init__(self, root):
        self.root = root
        self.root.title("AI象棋对战")
        self.root.geometry("1000x700")
        self.root.resizable(False, False)

        self.board = ChessBoard()
        self.ai = ChessAI()
        self.is_red_turn = True
        self.selected_piece = None
        self.possible_moves = []
        self.game_over = False
        self.ai_thinking = False

        self.state_history = []

        self.settings_window = None
        self.api_key_entry = None
        self.api_url_entry = None
        self.model_var = None

        self.setup_ui()

    def setup_ui(self):
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        left_frame = ttk.Frame(main_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(
            left_frame,
            width=540,
            height=600,
            bg="#DEB887",
            highlightthickness=2,
            highlightbackground="#8B4513",
        )
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.on_canvas_click)

        self.draw_board()

        right_frame = ttk.Frame(main_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=20)

        info_frame = ttk.LabelFrame(right_frame, text="游戏信息", padding=10)
        info_frame.pack(fill=tk.X, pady=10)

        self.status_label = ttk.Label(info_frame, text="游戏进行中", font=("Arial", 18, "bold"))
        self.status_label.pack()

        self.turn_label = ttk.Label(info_frame, text="当前轮到：红方", font=("Arial", 12))
        self.turn_label.pack(pady=5)

        control_frame = ttk.LabelFrame(right_frame, text="游戏控制", padding=10)
        control_frame.pack(fill=tk.X, pady=10)

        ttk.Button(control_frame, text="重新开始", command=self.restart_game).pack(fill=tk.X, pady=5)
        ttk.Button(control_frame, text="悔棋", command=self.undo_move).pack(fill=tk.X, pady=5)
        ttk.Button(control_frame, text="设置", command=self.open_settings_window).pack(fill=tk.X, pady=5)

        help_frame = ttk.LabelFrame(right_frame, text="说明", padding=10)
        help_frame.pack(fill=tk.BOTH, expand=True, pady=10)

        help_text = tk.Text(help_frame, height=12, width=30, wrap=tk.WORD)
        help_text.pack(fill=tk.BOTH, expand=True)
        help_text.insert(
            tk.END,
            "游戏规则：\n"
            "- 红方先手\n"
            "- 点击棋子选中\n"
            "- 点击目标位置移动\n"
            "- AI自动走黑方\n\n"
            "隐私说明：\n"
            "- API Key、URL、模型已移到“设置”页\n"
            "- 主界面不显示敏感信息\n"
        )
        help_text.config(state=tk.DISABLED)

    def open_settings_window(self):
        if self.settings_window and self.settings_window.winfo_exists():
            self.settings_window.lift()
            self.settings_window.focus_force()
            return

        self.settings_window = tk.Toplevel(self.root)
        self.settings_window.title("游戏设置")
        self.settings_window.geometry("420x320")
        self.settings_window.resizable(False, False)
        self.settings_window.transient(self.root)

        frame = ttk.LabelFrame(self.settings_window, text="AI设置", padding=12)
        frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=12)

        ttk.Label(frame, text="API Key:").pack(anchor=tk.W, pady=(0, 2))
        self.api_key_entry = ttk.Entry(frame, show="*", width=42)
        self.api_key_entry.pack(fill=tk.X, pady=(0, 10))
        self.api_key_entry.insert(0, config.api_key)

        ttk.Label(frame, text="API URL:").pack(anchor=tk.W, pady=(0, 2))
        self.api_url_entry = ttk.Entry(frame, width=42)
        self.api_url_entry.pack(fill=tk.X, pady=(0, 10))
        self.api_url_entry.insert(0, config.api_url)

        ttk.Label(frame, text="模型类型:").pack(anchor=tk.W, pady=(0, 2))
        self.model_var = tk.StringVar(value=config.model)
        model_combo = ttk.Combobox(
            frame,
            textvariable=self.model_var,
            values=["qwen-max", "qwen-plus", "qwen-turbo", "qwen-long", "qwen-vl-max", "qwen-vl-plus"],
            state="readonly",
            width=39,
        )
        model_combo.pack(fill=tk.X, pady=(0, 14))

        bottom = ttk.Frame(frame)
        bottom.pack(fill=tk.X)
        ttk.Button(bottom, text="保存设置", command=self.save_settings).pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 4))
        ttk.Button(bottom, text="关闭", command=self.settings_window.destroy).pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(4, 0))

    def draw_board(self):
        self.canvas.delete("all")

        x0 = self.BOARD_MARGIN
        y0 = self.BOARD_MARGIN
        x1 = x0 + (9 - 1) * self.CELL_SIZE
        y1 = y0 + (10 - 1) * self.CELL_SIZE

        # Outer border
        self.canvas.create_rectangle(x0, y0, x1, y1, outline="black", width=2)

        # Horizontal lines (10 ranks)
        for row in range(10):
            y = y0 + row * self.CELL_SIZE
            self.canvas.create_line(x0, y, x1, y, fill="black", width=1)

        # Vertical lines: border full, inner lines broken at river
        river_top = y0 + 4 * self.CELL_SIZE
        river_bottom = y0 + 5 * self.CELL_SIZE
        for col in range(9):
            x = x0 + col * self.CELL_SIZE
            if col in (0, 8):
                self.canvas.create_line(x, y0, x, y1, fill="black", width=1)
            else:
                self.canvas.create_line(x, y0, x, river_top, fill="black", width=1)
                self.canvas.create_line(x, river_bottom, x, y1, fill="black", width=1)

        # Palace diagonals
        self._draw_palace_diagonals()

        # River text
        self.canvas.create_text(x0 + 180, y0 + 270, text="楚河", font=("SimLi", 28, "bold"), fill="#8B4513")
        self.canvas.create_text(x0 + 300, y0 + 270, text="汉界", font=("SimLi", 28, "bold"), fill="#8B4513")

        for row in range(10):
            for col in range(9):
                piece = self.board.get_piece_at(row, col)
                if piece != ChessBoard.EMPTY:
                    self.draw_piece(row, col, piece)

        if self.selected_piece:
            row, col = self.selected_piece
            x, y = self.board_to_canvas(row, col)
            self.canvas.create_oval(
                x - self.PIECE_RADIUS,
                y - self.PIECE_RADIUS,
                x + self.PIECE_RADIUS,
                y + self.PIECE_RADIUS,
                outline="yellow",
                width=3,
            )

        for row, col in self.possible_moves:
            x, y = self.board_to_canvas(row, col)
            self.canvas.create_oval(x - 6, y - 6, x + 6, y + 6, fill="green", outline="green")

    def _draw_palace_diagonals(self):
        # Black palace (rows 0-2, cols 3-5)
        self._line_by_grid(0, 3, 2, 5)
        self._line_by_grid(0, 5, 2, 3)
        # Red palace (rows 7-9, cols 3-5)
        self._line_by_grid(7, 3, 9, 5)
        self._line_by_grid(7, 5, 9, 3)

    def _line_by_grid(self, row1, col1, row2, col2):
        x1, y1 = self.board_to_canvas(row1, col1)
        x2, y2 = self.board_to_canvas(row2, col2)
        self.canvas.create_line(x1, y1, x2, y2, fill="black", width=1)

    def board_to_canvas(self, row, col):
        x = self.BOARD_MARGIN + col * self.CELL_SIZE
        y = self.BOARD_MARGIN + row * self.CELL_SIZE
        return x, y

    def canvas_to_board(self, x, y):
        col_float = (x - self.BOARD_MARGIN) / self.CELL_SIZE
        row_float = (y - self.BOARD_MARGIN) / self.CELL_SIZE

        col = int(round(col_float))
        row = int(round(row_float))

        if not self.board.is_valid_pos(row, col):
            return None

        px, py = self.board_to_canvas(row, col)
        tolerance = self.CELL_SIZE * 0.42
        if abs(px - x) > tolerance or abs(py - y) > tolerance:
            return None

        return row, col

    def draw_piece(self, row, col, piece):
        x, y = self.board_to_canvas(row, col)

        fill_color = "#FF6B6B" if self.board.is_red(piece) else "#4A4A4A"
        self.canvas.create_oval(
            x - self.PIECE_RADIUS,
            y - self.PIECE_RADIUS,
            x + self.PIECE_RADIUS,
            y + self.PIECE_RADIUS,
            fill=fill_color,
            outline="black",
            width=2,
        )

        piece_name = ChessBoard.PIECE_NAMES.get(piece, "?")
        self.canvas.create_text(x, y, text=piece_name, font=("Arial", 14, "bold"), fill="white")

    def on_canvas_click(self, event):
        if self.game_over or self.ai_thinking or not self.is_red_turn:
            return

        pos = self.canvas_to_board(event.x, event.y)
        if pos is None:
            return

        row, col = pos
        piece = self.board.get_piece_at(row, col)

        if self.selected_piece and (row, col) in self.possible_moves:
            from_row, from_col = self.selected_piece
            self._push_state()
            if self.board.move_piece(from_row, from_col, row, col):
                self.selected_piece = None
                self.possible_moves = []
                self.is_red_turn = False
                self.update_status()
                self.draw_board()
                self.root.after(500, self.ai_move)
            else:
                self._discard_last_state_if_no_change()
            return

        if piece != ChessBoard.EMPTY and self.board.is_red(piece):
            self.selected_piece = (row, col)
            self.possible_moves = self.board.get_possible_moves(row, col)
            self.draw_board()
        else:
            self.selected_piece = None
            self.possible_moves = []
            self.draw_board()

    def ai_move(self):
        if self.game_over or self.is_red_turn:
            return

        self.ai_thinking = True
        self.status_label.config(text="AI正在思考...")
        self.root.update()

        thread = threading.Thread(target=self._ai_move_thread)
        thread.daemon = True
        thread.start()

    def _ai_move_thread(self):
        try:
            move = self.ai.get_best_move(self.board, False)
            if move:
                from_row, from_col, to_row, to_col = move
                self._push_state()
                if self.board.move_piece(from_row, from_col, to_row, to_col):
                    self.is_red_turn = True
                    self.root.after(0, self.update_status)
                    self.root.after(0, self.draw_board)
                else:
                    self._discard_last_state_if_no_change()
                    self.root.after(0, lambda: messagebox.showwarning("错误", "AI给出的走法无效"))
            else:
                self.root.after(0, lambda: messagebox.showinfo("提示", "AI无法决策，请检查设置页中的API配置"))
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("错误", f"AI出错: {e}"))
        finally:
            self.ai_thinking = False
            self.root.after(0, lambda: self.status_label.config(text="游戏进行中"))

    def update_status(self):
        turn_text = "红方" if self.is_red_turn else "黑方"
        self.turn_label.config(text=f"当前轮到：{turn_text}")

        if self.board.is_checkmate(True):
            self.game_over = True
            messagebox.showinfo("游戏结束", "黑方胜利")
        elif self.board.is_checkmate(False):
            self.game_over = True
            messagebox.showinfo("游戏结束", "红方胜利")

    def restart_game(self):
        self.board = ChessBoard()
        self.state_history = []
        self.is_red_turn = True
        self.selected_piece = None
        self.possible_moves = []
        self.game_over = False
        self.ai_thinking = False
        self.update_status()
        self.draw_board()

    def undo_move(self):
        if not self.state_history:
            messagebox.showinfo("提示", "没有可以悔棋的步数")
            return

        steps = 2 if len(self.state_history) >= 2 else 1
        snapshot = None
        for _ in range(steps):
            snapshot = self.state_history.pop()

        if snapshot:
            self.board.board = snapshot["board"]
            self.is_red_turn = snapshot["is_red_turn"]
            self.game_over = snapshot["game_over"]
            self.selected_piece = None
            self.possible_moves = []
            self.ai_thinking = False
            self.update_status()
            self.draw_board()

    def save_settings(self):
        if not self.api_key_entry or not self.api_url_entry or not self.model_var:
            return

        api_key = self.api_key_entry.get().strip()
        api_url = self.api_url_entry.get().strip()
        model = self.model_var.get().strip()

        if not api_key or not api_url or not model:
            messagebox.showwarning("警告", "API Key、URL和模型类型都不能为空")
            return

        config.api_key = api_key
        config.api_url = api_url
        config.model = model
        self.ai.update_config(api_key, api_url, model)

        if config.save():
            messagebox.showinfo("成功", "设置已保存")
        else:
            messagebox.showerror("错误", "保存设置失败")

    def _push_state(self):
        self.state_history.append(
            {
                "board": copy.deepcopy(self.board.board),
                "is_red_turn": self.is_red_turn,
                "game_over": self.game_over,
            }
        )

    def _discard_last_state_if_no_change(self):
        if self.state_history:
            self.state_history.pop()


def main():
    root = tk.Tk()
    app = ChessGameGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
