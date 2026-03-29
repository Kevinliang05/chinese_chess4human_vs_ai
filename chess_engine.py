class ChessBoard:
    EMPTY = 0
    RED_SOLDIER = 1
    RED_HORSE = 2
    RED_ELEPHANT = 3
    RED_ADVISOR = 4
    RED_KING = 5
    RED_ROOK = 6
    RED_CANNON = 7

    BLACK_SOLDIER = 11
    BLACK_HORSE = 12
    BLACK_ELEPHANT = 13
    BLACK_ADVISOR = 14
    BLACK_KING = 15
    BLACK_ROOK = 16
    BLACK_CANNON = 17

    PIECE_NAMES = {
        1: "兵",
        2: "马",
        3: "相",
        4: "士",
        5: "将",
        6: "车",
        7: "炮",
        11: "卒",
        12: "马",
        13: "象",
        14: "士",
        15: "将",
        16: "车",
        17: "炮",
    }

    def __init__(self):
        self.board = [[0] * 9 for _ in range(10)]
        self.init_board()
        self.move_history = []

    def init_board(self):
        self.board[9][0] = self.RED_ROOK
        self.board[9][1] = self.RED_HORSE
        self.board[9][2] = self.RED_ELEPHANT
        self.board[9][3] = self.RED_ADVISOR
        self.board[9][4] = self.RED_KING
        self.board[9][5] = self.RED_ADVISOR
        self.board[9][6] = self.RED_ELEPHANT
        self.board[9][7] = self.RED_HORSE
        self.board[9][8] = self.RED_ROOK

        self.board[7][1] = self.RED_CANNON
        self.board[7][7] = self.RED_CANNON

        for i in [0, 2, 4, 6, 8]:
            self.board[6][i] = self.RED_SOLDIER

        self.board[0][0] = self.BLACK_ROOK
        self.board[0][1] = self.BLACK_HORSE
        self.board[0][2] = self.BLACK_ELEPHANT
        self.board[0][3] = self.BLACK_ADVISOR
        self.board[0][4] = self.BLACK_KING
        self.board[0][5] = self.BLACK_ADVISOR
        self.board[0][6] = self.BLACK_ELEPHANT
        self.board[0][7] = self.BLACK_HORSE
        self.board[0][8] = self.BLACK_ROOK

        self.board[2][1] = self.BLACK_CANNON
        self.board[2][7] = self.BLACK_CANNON

        for i in [0, 2, 4, 6, 8]:
            self.board[3][i] = self.BLACK_SOLDIER

    def is_red(self, piece):
        return 1 <= piece <= 7

    def is_black(self, piece):
        return 11 <= piece <= 17

    def is_valid_pos(self, row, col):
        return 0 <= row < 10 and 0 <= col < 9

    def get_piece_at(self, row, col):
        if self.is_valid_pos(row, col):
            return self.board[row][col]
        return None

    def move_piece(self, from_row, from_col, to_row, to_col):
        if not self.is_valid_pos(from_row, from_col) or not self.is_valid_pos(to_row, to_col):
            return False

        piece = self.board[from_row][from_col]
        if piece == self.EMPTY:
            return False

        if (to_row, to_col) not in self.get_possible_moves(from_row, from_col):
            return False

        if not self._is_move_legal(from_row, from_col, to_row, to_col, self.is_red(piece)):
            return False

        self.board[to_row][to_col] = piece
        self.board[from_row][from_col] = self.EMPTY
        self.move_history.append(((from_row, from_col), (to_row, to_col)))
        return True

    def get_possible_moves(self, row, col):
        piece = self.board[row][col]
        if piece == self.EMPTY:
            return []

        piece_type = piece % 10

        if piece_type == 1:
            return self._get_soldier_moves(row, col, piece)
        if piece_type == 2:
            return self._get_horse_moves(row, col, piece)
        if piece_type == 3:
            return self._get_elephant_moves(row, col, piece)
        if piece_type == 4:
            return self._get_advisor_moves(row, col, piece)
        if piece_type == 5:
            return self._get_king_moves(row, col, piece)
        if piece_type == 6:
            return self._get_rook_moves(row, col, piece)
        if piece_type == 7:
            return self._get_cannon_moves(row, col, piece)

        return []

    def get_all_legal_moves(self, is_red_turn):
        moves = []
        for row in range(10):
            for col in range(9):
                piece = self.board[row][col]
                if piece == self.EMPTY:
                    continue
                if is_red_turn and not self.is_red(piece):
                    continue
                if not is_red_turn and not self.is_black(piece):
                    continue
                for to_row, to_col in self.get_possible_moves(row, col):
                    if self._is_move_legal(row, col, to_row, to_col, is_red_turn):
                        moves.append((row, col, to_row, to_col))
        return moves

    def _get_soldier_moves(self, row, col, piece):
        moves = []
        is_red = self.is_red(piece)
        direction = -1 if is_red else 1

        new_row = row + direction
        if self.is_valid_pos(new_row, col):
            target = self.board[new_row][col]
            if target == self.EMPTY or (is_red and self.is_black(target)) or (not is_red and self.is_red(target)):
                moves.append((new_row, col))

        if (is_red and row <= 4) or (not is_red and row >= 5):
            for dc in [-1, 1]:
                new_col = col + dc
                if self.is_valid_pos(row, new_col):
                    target = self.board[row][new_col]
                    if target == self.EMPTY or (is_red and self.is_black(target)) or (not is_red and self.is_red(target)):
                        moves.append((row, new_col))

        return moves

    def _get_horse_moves(self, row, col, piece):
        moves = []
        is_red = self.is_red(piece)

        horse_moves = [
            (-2, -1),
            (-2, 1),
            (-1, -2),
            (-1, 2),
            (1, -2),
            (1, 2),
            (2, -1),
            (2, 1),
        ]

        for dr, dc in horse_moves:
            new_row, new_col = row + dr, col + dc
            if self.is_valid_pos(new_row, new_col):
                target = self.board[new_row][new_col]
                if target == self.EMPTY or (is_red and self.is_black(target)) or (not is_red and self.is_red(target)):
                    moves.append((new_row, new_col))

        return moves

    def _get_elephant_moves(self, row, col, piece):
        moves = []
        is_red = self.is_red(piece)

        elephant_moves = [(-2, -2), (-2, 2), (2, -2), (2, 2)]

        for dr, dc in elephant_moves:
            new_row, new_col = row + dr, col + dc
            if self.is_valid_pos(new_row, new_col):
                if (is_red and new_row >= 5) or (not is_red and new_row <= 4):
                    target = self.board[new_row][new_col]
                    if target == self.EMPTY or (is_red and self.is_black(target)) or (not is_red and self.is_red(target)):
                        moves.append((new_row, new_col))

        return moves

    def _get_advisor_moves(self, row, col, piece):
        moves = []
        is_red = self.is_red(piece)

        valid_rows = range(7, 10) if is_red else range(0, 3)
        valid_cols = range(3, 6)

        advisor_moves = [(-1, -1), (-1, 1), (1, -1), (1, 1)]

        for dr, dc in advisor_moves:
            new_row, new_col = row + dr, col + dc
            if new_row in valid_rows and new_col in valid_cols:
                target = self.board[new_row][new_col]
                if target == self.EMPTY or (is_red and self.is_black(target)) or (not is_red and self.is_red(target)):
                    moves.append((new_row, new_col))

        return moves

    def _get_king_moves(self, row, col, piece):
        moves = []
        is_red = self.is_red(piece)

        valid_rows = range(7, 10) if is_red else range(0, 3)
        valid_cols = range(3, 6)

        king_moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dr, dc in king_moves:
            new_row, new_col = row + dr, col + dc
            if new_row in valid_rows and new_col in valid_cols:
                target = self.board[new_row][new_col]
                if target == self.EMPTY or (is_red and self.is_black(target)) or (not is_red and self.is_red(target)):
                    moves.append((new_row, new_col))

        return moves

    def _get_rook_moves(self, row, col, piece):
        moves = []
        is_red = self.is_red(piece)

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_row, new_col = row + dr, col + dc
            while self.is_valid_pos(new_row, new_col):
                target = self.board[new_row][new_col]
                if target == self.EMPTY:
                    moves.append((new_row, new_col))
                elif (is_red and self.is_black(target)) or (not is_red and self.is_red(target)):
                    moves.append((new_row, new_col))
                    break
                else:
                    break
                new_row += dr
                new_col += dc

        return moves

    def _get_cannon_moves(self, row, col, piece):
        moves = []
        is_red = self.is_red(piece)

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_row, new_col = row + dr, col + dc
            jumped = False
            while self.is_valid_pos(new_row, new_col):
                target = self.board[new_row][new_col]
                if target == self.EMPTY:
                    if not jumped:
                        moves.append((new_row, new_col))
                elif not jumped:
                    jumped = True
                elif (is_red and self.is_black(target)) or (not is_red and self.is_red(target)):
                    moves.append((new_row, new_col))
                    break
                else:
                    break
                new_row += dr
                new_col += dc

        return moves

    def find_king(self, is_red_turn):
        target = self.RED_KING if is_red_turn else self.BLACK_KING
        for row in range(10):
            for col in range(9):
                if self.board[row][col] == target:
                    return row, col
        return None

    def is_in_check(self, is_red_turn):
        king_pos = self.find_king(is_red_turn)
        if king_pos is None:
            return True

        king_row, king_col = king_pos
        enemy_is_red = not is_red_turn

        if self._is_attacked_by_general_face_to_face(king_row, king_col, enemy_is_red):
            return True

        for row in range(10):
            for col in range(9):
                piece = self.board[row][col]
                if piece == self.EMPTY:
                    continue
                if enemy_is_red and not self.is_red(piece):
                    continue
                if (not enemy_is_red) and not self.is_black(piece):
                    continue

                if (king_row, king_col) in self.get_possible_moves(row, col):
                    return True

        return False

    def is_checkmate(self, is_red_turn):
        # 将死定义：被将军且无任何合法应对手段。
        if self.find_king(is_red_turn) is None:
            return True
        return self.is_in_check(is_red_turn) and not self.get_all_legal_moves(is_red_turn)

    def _is_move_legal(self, from_row, from_col, to_row, to_col, moving_side_is_red):
        moving_piece = self.board[from_row][from_col]
        target_piece = self.board[to_row][to_col]

        self.board[to_row][to_col] = moving_piece
        self.board[from_row][from_col] = self.EMPTY

        illegal = self.is_in_check(moving_side_is_red)

        self.board[from_row][from_col] = moving_piece
        self.board[to_row][to_col] = target_piece

        return not illegal

    def _is_attacked_by_general_face_to_face(self, king_row, king_col, enemy_is_red):
        enemy_king = self.RED_KING if enemy_is_red else self.BLACK_KING

        for row in range(10):
            if self.board[row][king_col] == enemy_king:
                step = 1 if row < king_row else -1
                blocked = False
                for r in range(row + step, king_row, step):
                    if self.board[r][king_col] != self.EMPTY:
                        blocked = True
                        break
                return not blocked

        return False
