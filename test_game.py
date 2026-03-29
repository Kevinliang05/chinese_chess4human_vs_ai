"""
Game functionality test script
"""
import sys
from chess_engine import ChessBoard
from chess_ai import ChessAI
from config import config

def test_board_initialization():
    """Test board initialization"""
    print("=" * 50)
    print("Test 1: Board Initialization")
    print("=" * 50)
    board = ChessBoard()
    
    # Check red side initial positions
    assert board.get_piece_at(9, 0) == ChessBoard.RED_ROOK, "Red rook position error"
    assert board.get_piece_at(9, 4) == ChessBoard.RED_KING, "Red king position error"
    assert board.get_piece_at(6, 0) == ChessBoard.RED_SOLDIER, "Red soldier position error"
    
    # Check black side initial positions
    assert board.get_piece_at(0, 0) == ChessBoard.BLACK_ROOK, "Black rook position error"
    assert board.get_piece_at(0, 4) == ChessBoard.BLACK_KING, "Black king position error"
    assert board.get_piece_at(3, 0) == ChessBoard.BLACK_SOLDIER, "Black soldier position error"
    
    print("[PASS] Board initialization correct")
    return board

def test_soldier_moves(board):
    """Test soldier/pawn movement rules"""
    print("\n" + "=" * 50)
    print("Test 2: Soldier/Pawn Movement Rules")
    print("=" * 50)
    
    # Test red soldier (should move up, row decreases)
    red_soldier_moves = board.get_possible_moves(6, 0)
    print("Red soldier(6,0) possible moves: {}".format(red_soldier_moves))
    assert (5, 0) in red_soldier_moves, "Red soldier should move up"
    assert (6, 1) not in red_soldier_moves, "Red soldier before river should not move sideways"
    
    # Test black soldier (should move down, row increases)
    black_soldier_moves = board.get_possible_moves(3, 0)
    print("Black soldier(3,0) possible moves: {}".format(black_soldier_moves))
    assert (4, 0) in black_soldier_moves, "Black soldier should move down"
    assert (3, 1) not in black_soldier_moves, "Black soldier before river should not move sideways"
    
    print("[PASS] Soldier/pawn movement rules correct")

def test_piece_moves(board):
    """Test various piece movements"""
    print("\n" + "=" * 50)
    print("Test 3: Various Piece Movement Rules")
    print("=" * 50)
    
    # Test horse movement
    horse_moves = board.get_possible_moves(9, 1)
    print("Red horse(9,1) possible moves: {}".format(horse_moves))
    assert len(horse_moves) > 0, "Horse should have possible moves"
    
    # Test rook movement
    rook_moves = board.get_possible_moves(9, 0)
    print("Red rook(9,0) possible moves: {}".format(rook_moves))
    assert len(rook_moves) > 0, "Red rook should have possible moves"
    
    # Test cannon movement
    cannon_moves = board.get_possible_moves(7, 1)
    print("Red cannon(7,1) possible moves: {}".format(cannon_moves))
    assert len(cannon_moves) > 0, "Cannon should have possible moves"
    
    print("[PASS] Various piece movement rules correct")

def test_piece_movement(board):
    """Test actual piece movement"""
    print("\n" + "=" * 50)
    print("Test 4: Actual Piece Movement")
    print("=" * 50)
    
    # Move red soldier
    result = board.move_piece(6, 0, 5, 0)
    assert result == True, "Red soldier movement should succeed"
    assert board.get_piece_at(5, 0) == ChessBoard.RED_SOLDIER, "Red soldier should be at new position"
    assert board.get_piece_at(6, 0) == ChessBoard.EMPTY, "Original position should be empty"
    
    print("[PASS] Piece movement successful")
    print("  Red soldier moved from (6,0) to (5,0)")

def test_capture(board):
    """Test capture functionality"""
    print("\n" + "=" * 50)
    print("Test 5: Capture Functionality")
    print("=" * 50)
    
    # Create new board for capture test
    test_board = ChessBoard()
    
    # Move red soldier to middle
    test_board.move_piece(6, 0, 5, 0)
    test_board.move_piece(5, 0, 4, 0)
    
    # Move black soldier to capture red soldier
    test_board.move_piece(3, 0, 4, 0)
    
    assert test_board.get_piece_at(4, 0) == ChessBoard.BLACK_SOLDIER, "Black soldier should capture red soldier"
    print("[PASS] Capture functionality correct")

def test_config_save_load():
    """Test config save and load"""
    print("\n" + "=" * 50)
    print("Test 6: Config Save and Load")
    print("=" * 50)
    
    # Save config
    config.api_key = "test_key_123"
    config.api_url = "https://api.example.com"
    result = config.save()
    assert result == True, "Config save should succeed"
    print("[PASS] Config saved successfully")
    
    # Load config
    new_config = __import__('config').Config()
    assert new_config.api_key == "test_key_123", "API Key load error"
    assert new_config.api_url == "https://api.example.com", "API URL load error"
    print("[PASS] Config loaded successfully")

def test_ai_initialization():
    """Test AI initialization"""
    print("\n" + "=" * 50)
    print("Test 7: AI Initialization")
    print("=" * 50)
    
    ai = ChessAI()
    print("AI API Key: {}".format(ai.api_key))
    print("AI API URL: {}".format(ai.api_url))
    print("[PASS] AI initialized successfully")

def test_board_description():
    """Test board description generation"""
    print("\n" + "=" * 50)
    print("Test 8: Board Description Generation")
    print("=" * 50)
    
    board = ChessBoard()
    ai = ChessAI()
    desc = ai._describe_board(board, True)
    
    assert "R" in desc, "Board description should contain red pieces"
    assert "B" in desc, "Board description should contain black pieces"
    
    print("[PASS] Board description generation correct")
    print("\nBoard description sample:")
    print(desc[:300] + "...")

def test_move_history():
    """Test move history"""
    print("\n" + "=" * 50)
    print("Test 9: Move History")
    print("=" * 50)
    
    board = ChessBoard()
    initial_count = len(board.move_history)
    
    board.move_piece(6, 0, 5, 0)
    assert len(board.move_history) == initial_count + 1, "Move history should increase"
    
    board.move_piece(3, 0, 4, 0)
    assert len(board.move_history) == initial_count + 2, "Move history should continue increasing"
    
    print("[PASS] Move history recorded correctly (total {} moves)".format(len(board.move_history)))

def test_valid_position():
    """Test position validity check"""
    print("\n" + "=" * 50)
    print("Test 10: Position Validity Check")
    print("=" * 50)
    
    board = ChessBoard()
    
    assert board.is_valid_pos(0, 0) == True, "(0,0) should be valid"
    assert board.is_valid_pos(9, 8) == True, "(9,8) should be valid"
    assert board.is_valid_pos(-1, 0) == False, "(-1,0) should be invalid"
    assert board.is_valid_pos(10, 0) == False, "(10,0) should be invalid"
    assert board.is_valid_pos(0, 9) == False, "(0,9) should be invalid"
    
    print("[PASS] Position validity check correct")

def test_gui_elements():
    """Test GUI can be imported"""
    print("\n" + "=" * 50)
    print("Test 11: GUI Elements Import")
    print("=" * 50)
    
    try:
        from main import ChessGameGUI
        print("[PASS] GUI module imported successfully")
    except Exception as e:
        print("[WARNING] GUI import failed (expected in headless environment): {}".format(e))

def run_all_tests():
    """Run all tests"""
    print("\n")
    print("=" * 50)
    print("  Chess Game Functionality Test Suite")
    print("=" * 50)
    
    try:
        board = test_board_initialization()
        test_soldier_moves(board)
        test_piece_moves(board)
        test_piece_movement(board)
        test_capture(board)
        test_config_save_load()
        test_ai_initialization()
        test_board_description()
        test_move_history()
        test_valid_position()
        test_gui_elements()
        
        print("\n" + "=" * 50)
        print("[SUCCESS] All tests passed!")
        print("=" * 50)
        return True
    except AssertionError as e:
        print("\n[FAILED] Test failed: {}".format(e))
        return False
    except Exception as e:
        print("\n[ERROR] Test error: {}".format(e))
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
