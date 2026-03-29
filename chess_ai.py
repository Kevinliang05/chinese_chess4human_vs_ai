import random
import re
from typing import Dict, List, Optional, Tuple

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from config import config

Move = Tuple[int, int, int, int]


class ChessAI:
    CN_NUMS = {1: "一", 2: "二", 3: "三", 4: "四", 5: "五", 6: "六", 7: "七", 8: "八", 9: "九"}
    DIGIT_TO_CN = {str(k): v for k, v in CN_NUMS.items()}
    PIECE_CANONICAL = {
        "车": "车",
        "俥": "车",
        "馬": "马",
        "傌": "马",
        "马": "马",
        "象": "象",
        "相": "象",
        "士": "士",
        "仕": "士",
        "将": "将",
        "將": "将",
        "帅": "将",
        "帥": "将",
        "炮": "炮",
        "砲": "炮",
        "兵": "卒",
        "卒": "卒",
    }
    TYPE_TO_CANONICAL = {1: "卒", 2: "马", 3: "象", 4: "士", 5: "将", 6: "车", 7: "炮"}

    def __init__(self):
        self.api_key = config.api_key
        self.api_url = config.api_url
        self.model = config.model

    def update_config(self, api_key, api_url, model):
        self.api_key = api_key
        self.api_url = api_url
        self.model = model

    def get_best_move(self, board, is_red_turn) -> Optional[Move]:
        legal_moves = self._get_all_legal_moves(board, is_red_turn)
        if not legal_moves:
            return None

        if not self.api_key or not self.api_url or not self.model:
            return None

        try:
            move_text = self._invoke_model_for_move(board, is_red_turn, legal_moves)
        except Exception as e:
            # Only fallback when model request failed (offline / timeout / API error).
            print(f"LLM call failed, fallback enabled: {e}")
            return self._choose_fallback_move(board, legal_moves)

        if not move_text:
            # Empty response is treated as model unavailable.
            return self._choose_fallback_move(board, legal_moves)

        move = self._match_notation_to_move(move_text, board, is_red_turn, legal_moves)
        if move:
            return move

        # Retry once with stronger correction prompt if model replied but format was invalid.
        try:
            corrected_text = self._invoke_model_for_move(
                board,
                is_red_turn,
                legal_moves,
                previous_output=move_text,
                force_strict=True,
            )
            if corrected_text:
                corrected_move = self._match_notation_to_move(corrected_text, board, is_red_turn, legal_moves)
                if corrected_move:
                    return corrected_move
        except Exception as e:
            print(f"LLM retry failed: {e}")
            return self._choose_fallback_move(board, legal_moves)

        print(f"LLM returned unusable move text: {move_text}")
        return None

    def _invoke_model_for_move(
        self,
        board,
        is_red_turn,
        legal_moves: List[Move],
        previous_output: str = "",
        force_strict: bool = False,
    ) -> str:
        chain = self._build_chain()

        side_text = "红方" if is_red_turn else "黑方"
        board_state = self._describe_board_cn(board)
        legal_text = "、".join(self._move_to_notation(board, move, is_red_turn) for move in legal_moves)

        repair_hint = ""
        if force_strict:
            repair_hint = (
                "\n你上一次输出不合法："
                f"{previous_output}\n"
                "必须从“可选合法棋步”中原样选择一条，只输出这一条，不要解释。"
            )

        prompt_text = (
            "你现在是一个中国象棋AI对手，只负责下棋，不要多余解释。\n"
            "规则：只能走合法棋步，格式严格为“炮二平五”“马八进七”这种。\n\n"
            "当前棋盘状态（红方是w玩家，黑方是你）：\n"
            f"{board_state}\n"
            f"轮到{side_text}走。\n"
            f"可选合法棋步：{legal_text}\n"
            f"{repair_hint}\n"
            "请只输出一步合法棋步："
        )

        result = chain.invoke({"user_prompt": prompt_text})
        content = getattr(result, "content", "")
        if isinstance(content, str):
            return content.strip()
        if isinstance(content, list):
            texts = []
            for item in content:
                if isinstance(item, dict) and item.get("type") == "text":
                    texts.append(item.get("text", ""))
            return "\n".join([t for t in texts if t]).strip()
        return ""

    def _build_chain(self):
        llm = ChatOpenAI(
            model=self.model,
            api_key=self.api_key,
            base_url=self._build_base_url(),
            temperature=0,
            timeout=30,
        )
        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "你是中国象棋引擎。你必须输出且只能输出一步合法棋步，禁止解释。",
                ),
                ("human", "{user_prompt}"),
            ]
        )
        return prompt | llm

    def _build_base_url(self) -> str:
        url = (self.api_url or "").strip().rstrip("/")
        if not url:
            return ""
        if url.endswith("/chat/completions"):
            return url[: -len("/chat/completions")]
        return url

    def _describe_board_cn(self, board) -> str:
        red_parts = []
        black_parts = []

        red_name = {1: "兵", 2: "马", 3: "相", 4: "仕", 5: "帅", 6: "车", 7: "炮"}
        black_name = {11: "卒", 12: "马", 13: "象", 14: "士", 15: "将", 16: "车", 17: "炮"}

        for row in range(10):
            for col in range(9):
                piece = board.get_piece_at(row, col)
                if piece == 0:
                    continue
                x = col + 1
                y = 10 - row
                if board.is_red(piece):
                    red_parts.append(f"{red_name.get(piece, '?')}({x},{y})")
                else:
                    black_parts.append(f"{black_name.get(piece, '?')}({x},{y})")

        red_text = "，".join(red_parts) if red_parts else "无"
        black_text = "，".join(black_parts) if black_parts else "无"
        return f"红方：{red_text}\n黑方：{black_text}"

    def _match_notation_to_move(self, response_text: str, board, is_red_turn, legal_moves: List[Move]) -> Optional[Move]:
        target = self._extract_notation(response_text)
        if not target:
            return None

        candidates: Dict[str, List[Move]] = {}
        for move in legal_moves:
            n = self._normalize_notation(self._move_to_notation(board, move, is_red_turn))
            candidates.setdefault(n, []).append(move)

        matched = candidates.get(target)
        if not matched:
            return None

        # If the same notation maps to multiple moves, pick one deterministically.
        return matched[0]

    def _extract_notation(self, text: str) -> str:
        normalized_text = self._clean_text(text)
        match = re.search(r"[车马象相士仕将帅炮兵卒][一二三四五六七八九123456789][进退平][一二三四五六七八九123456789]", normalized_text)
        if not match:
            return ""
        return self._normalize_notation(match.group(0))

    def _normalize_notation(self, notation: str) -> str:
        raw = self._clean_text(notation)
        if len(raw) < 4:
            return ""

        piece = self.PIECE_CANONICAL.get(raw[0], raw[0])
        a = self._normalize_num(raw[1])
        action = raw[2]
        b = self._normalize_num(raw[3])
        if action not in ("进", "退", "平"):
            return ""
        if not a or not b:
            return ""
        return f"{piece}{a}{action}{b}"

    def _clean_text(self, text: str) -> str:
        return re.sub(r"[\s\"'，,。；;：:（）()【】\[\]]", "", str(text or ""))

    def _normalize_num(self, ch: str) -> str:
        if ch in self.DIGIT_TO_CN:
            return self.DIGIT_TO_CN[ch]
        if ch in self.CN_NUMS.values():
            return ch
        return ""

    def _move_to_notation(self, board, move: Move, is_red_turn: bool) -> str:
        from_row, from_col, to_row, to_col = move
        piece = board.get_piece_at(from_row, from_col)
        piece_type = piece % 10
        piece_char = self.TYPE_TO_CANONICAL.get(piece_type, "?")

        from_file = self._file_to_cn(from_col, is_red_turn)
        to_file = self._file_to_cn(to_col, is_red_turn)

        if to_col == from_col:
            action = self._forward_or_backward(from_row, to_row, is_red_turn)
            steps = abs(to_row - from_row)
            target = self.CN_NUMS.get(steps, str(steps))
        elif to_row == from_row:
            action = "平"
            target = to_file
        else:
            action = self._forward_or_backward(from_row, to_row, is_red_turn)
            # Horse/elephant/advisor use destination file in traditional notation.
            target = to_file

        return f"{piece_char}{from_file}{action}{target}"

    def _file_to_cn(self, col: int, is_red_turn: bool) -> str:
        file_num = 9 - col if is_red_turn else col + 1
        return self.CN_NUMS[file_num]

    def _forward_or_backward(self, from_row: int, to_row: int, is_red_turn: bool) -> str:
        if is_red_turn:
            return "进" if to_row < from_row else "退"
        return "进" if to_row > from_row else "退"

    def _get_all_legal_moves(self, board, is_red_turn) -> List[Move]:
        if hasattr(board, "get_all_legal_moves"):
            return board.get_all_legal_moves(is_red_turn)

        moves = []
        for row in range(10):
            for col in range(9):
                piece = board.get_piece_at(row, col)
                if piece == 0:
                    continue
                if is_red_turn and not board.is_red(piece):
                    continue
                if not is_red_turn and not board.is_black(piece):
                    continue
                for to_row, to_col in board.get_possible_moves(row, col):
                    moves.append((row, col, to_row, to_col))
        return moves

    def _choose_fallback_move(self, board, legal_moves: List[Move]) -> Optional[Move]:
        if not legal_moves:
            return None

        capture_moves = []
        for from_row, from_col, to_row, to_col in legal_moves:
            if board.get_piece_at(to_row, to_col) != 0:
                capture_moves.append((from_row, from_col, to_row, to_col))

        pool = capture_moves if capture_moves else legal_moves
        return random.choice(pool)

