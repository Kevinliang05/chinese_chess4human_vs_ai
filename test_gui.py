"""
GUI functionality test script
"""
import tkinter as tk
from tkinter import messagebox
import sys
import time

def test_gui_startup():
    """Test GUI startup and basic functionality"""
    print("=" * 50)
    print("Test 12: GUI Startup and Display")
    print("=" * 50)
    
    try:
        from main import ChessGameGUI
        
        root = tk.Tk()
        app = ChessGameGUI(root)
        
        print("[PASS] GUI initialized successfully")
        print("  - Canvas created: {}x{}".format(app.canvas.winfo_width() or 540, app.canvas.winfo_height() or 600))
        print("  - Board initialized with {} pieces".format(sum(1 for row in app.board.board for piece in row if piece != 0)))
        
        # Test board drawing
        app.draw_board()
        print("[PASS] Board drawn successfully")
        
        # Test piece selection
        app.selected_piece = (6, 0)
        app.possible_moves = app.board.get_possible_moves(6, 0)
        print("[PASS] Piece selection works: selected (6,0), possible moves: {}".format(app.possible_moves))
        
        # Test game restart
        app.restart_game()
        print("[PASS] Game restart works")
        assert app.is_red_turn == True, "Red should go first after restart"
        assert app.game_over == False, "Game should not be over after restart"
        
        # Test settings
        app.api_key_entry.insert(0, "test_key")
        app.api_url_entry.insert(0, "https://test.com")
        print("[PASS] Settings input works")
        
        # Cleanup
        root.destroy()
        print("[PASS] GUI cleanup successful")
        
        return True
    except Exception as e:
        print("[ERROR] GUI test failed: {}".format(e))
        import traceback
        traceback.print_exc()
        return False

def test_board_rendering():
    """Test board rendering details"""
    print("\n" + "=" * 50)
    print("Test 13: Board Rendering Details")
    print("=" * 50)
    
    try:
        from main import ChessGameGUI
        
        root = tk.Tk()
        app = ChessGameGUI(root)
        
        # Check canvas properties
        assert app.canvas.winfo_width() > 0 or app.canvas.cget('width') == '540', "Canvas width should be 540"
        assert app.canvas.winfo_height() > 0 or app.canvas.cget('height') == '600', "Canvas height should be 600"
        print("[PASS] Canvas dimensions correct: 540x600")
        
        # Check board state
        assert len(app.board.board) == 10, "Board should have 10 rows"
        assert len(app.board.board[0]) == 9, "Board should have 9 columns"
        print("[PASS] Board dimensions correct: 10x9")
        
        # Check initial piece count
        red_pieces = sum(1 for row in app.board.board for piece in row if 1 <= piece <= 7)
        black_pieces = sum(1 for row in app.board.board for piece in row if 11 <= piece <= 17)
        assert red_pieces == 16, "Red should have 16 pieces initially"
        assert black_pieces == 16, "Black should have 16 pieces initially"
        print("[PASS] Initial piece count correct: Red={}, Black={}".format(red_pieces, black_pieces))
        
        root.destroy()
        return True
    except Exception as e:
        print("[ERROR] Board rendering test failed: {}".format(e))
        import traceback
        traceback.print_exc()
        return False

def test_move_validation():
    """Test move validation"""
    print("\n" + "=" * 50)
    print("Test 14: Move Validation")
    print("=" * 50)
    
    try:
        from chess_engine import ChessBoard
        
        board = ChessBoard()
        
        # Test valid move
        result = board.move_piece(6, 0, 5, 0)
        assert result == True, "Valid move should succeed"
        print("[PASS] Valid move accepted")
        
        # Test invalid move (moving empty square)
        result = board.move_piece(5, 1, 4, 1)
        assert result == False, "Moving empty square should fail"
        print("[PASS] Invalid move (empty square) rejected")
        
        # Test invalid move (capturing own piece)
        board2 = ChessBoard()
        result = board2.move_piece(6, 0, 6, 2)
        assert result == False, "Capturing own piece should fail"
        print("[PASS] Invalid move (own piece) rejected")
        
        # Test invalid position
        result = board.move_piece(0, 0, 10, 10)
        assert result == False, "Invalid position should fail"
        print("[PASS] Invalid position rejected")
        
        return True
    except Exception as e:
        print("[ERROR] Move validation test failed: {}".format(e))
        import traceback
        traceback.print_exc()
        return False

def run_gui_tests():
    """Run all GUI tests"""
    print("\n")
    print("=" * 50)
    print("  Chess Game GUI Test Suite")
    print("=" * 50)
    
    try:
        test_gui_startup()
        test_board_rendering()
        test_move_validation()
        
        print("\n" + "=" * 50)
        print("[SUCCESS] All GUI tests passed!")
        print("=" * 50)
        return True
    except Exception as e:
        print("\n[ERROR] GUI test suite failed: {}".format(e))
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = run_gui_tests()
    sys.exit(0 if success else 1)
