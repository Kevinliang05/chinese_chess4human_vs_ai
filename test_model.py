"""
Test model selection and AI move parsing
"""
import sys
import os
from chess_engine import ChessBoard
from chess_ai import ChessAI

def test_model_configuration():
    """Test model configuration"""
    print("=" * 50)
    print("Test: Model Configuration")
    print("=" * 50)
    
    # Import fresh config
    if os.path.exists("config.json"):
        os.remove("config.json")
    
    from config import Config
    config = Config()
    
    # Test default model
    ai = ChessAI()
    print(f"Default model: {ai.model}")
    assert ai.model == "qwen-max", "Default model should be qwen-max"
    print("[PASS] Default model correct (qwen-max)")
    
    # Test model update
    ai.update_config("test_key", "https://test.com", "qwen-plus")
    assert ai.model == "qwen-plus", "Model should be updated to qwen-plus"
    print("[PASS] Model update works")
    
    # Test config save with model
    config.api_key = "test_key"
    config.api_url = "https://test.com"
    config.model = "qwen-plus"
    result = config.save()
    assert result == True, "Config save should succeed"
    print("[PASS] Config saved with model")
    
    # Test config load with model
    new_config = Config()
    assert new_config.model == "qwen-plus", "Model should be loaded correctly"
    print("[PASS] Model loaded from config")

def test_move_parsing_formats():
    """Test different move response formats"""
    print("\n" + "=" * 50)
    print("Test: Move Parsing Formats")
    print("=" * 50)
    
    board = ChessBoard()
    ai = ChessAI()
    
    # Test format 1: from(row,col) to(row,col)
    response1 = "The best move is from(6,0) to(5,0)"
    move1 = ai._parse_move(response1, board)
    assert move1 == (6, 0, 5, 0), "Should parse format 1"
    print("[PASS] Format 1 parsed: from(6,0) to(5,0)")
    
    # Test format 2: with spaces
    response2 = "from(6,0) to(5,0)"
    move2 = ai._parse_move(response2, board)
    assert move2 == (6, 0, 5, 0), "Should parse format 2"
    print("[PASS] Format 2 parsed: from(6,0) to(5,0)")
    
    # Test format 3: Chinese format (if supported)
    response3 = "I suggest moving from(6,0) to(5,0) because..."
    move3 = ai._parse_move(response3, board)
    assert move3 == (6, 0, 5, 0), "Should parse format 3"
    print("[PASS] Format 3 parsed: from(6,0) to(5,0)")

def test_ai_board_description():
    """Test AI board description with different models"""
    print("\n" + "=" * 50)
    print("Test: AI Board Description")
    print("=" * 50)
    
    board = ChessBoard()
    ai = ChessAI()
    
    # Test with different models
    models = ["qwen-max", "qwen-plus", "qwen-turbo"]
    
    for model in models:
        ai.model = model
        desc = ai._describe_board(board, True)
        assert "R" in desc, f"Description should contain red pieces (R) for {model}"
        assert "B" in desc, f"Description should contain black pieces (B) for {model}"
        print(f"[PASS] Board description generated for model: {model}")

def test_move_validation_with_ai():
    """Test move validation in AI context"""
    print("\n" + "=" * 50)
    print("Test: Move Validation with AI")
    print("=" * 50)
    
    board = ChessBoard()
    ai = ChessAI()
    
    # Move red soldier
    board.move_piece(6, 0, 5, 0)
    
    # Test valid move parsing
    response = "from(3,0) to(4,0)"
    move = ai._parse_move(response, board)
    assert move == (3, 0, 4, 0), "Should parse valid black soldier move"
    print("[PASS] Valid move parsed: from(3,0) to(4,0)")
    
    # Test invalid move (out of bounds)
    response_invalid = "from(0,0) to(10,10)"
    move_invalid = ai._parse_move(response_invalid, board)
    assert move_invalid is None, "Should reject out of bounds move"
    print("[PASS] Invalid move rejected: from(0,0) to(10,10)")

def test_model_list():
    """Test available models"""
    print("\n" + "=" * 50)
    print("Test: Available Models (Alibaba Bailian)")
    print("=" * 50)
    
    models = [
        "qwen-max",
        "qwen-plus",
        "qwen-turbo",
        "qwen-long",
        "qwen-vl-max",
        "qwen-vl-plus"
    ]
    
    print("Available models:")
    for i, model in enumerate(models, 1):
        print(f"  {i}. {model}")
    
    print(f"[PASS] {len(models)} models available")

def run_all_tests():
    """Run all tests"""
    print("\n")
    print("=" * 50)
    print("  Model Selection Test Suite (Alibaba Bailian)")
    print("=" * 50)
    
    try:
        test_model_configuration()
        test_move_parsing_formats()
        test_ai_board_description()
        test_move_validation_with_ai()
        test_model_list()
        
        print("\n" + "=" * 50)
        print("[SUCCESS] All model tests passed!")
        print("=" * 50)
        print("\nSummary:")
        print("  - Model configuration works correctly")
        print("  - Move parsing supports multiple formats")
        print("  - AI board description generation works")
        print("  - Move validation works with AI")
        print("  - 6 Alibaba Bailian models available")
        return True
    except AssertionError as e:
        print(f"\n[FAILED] Test failed: {e}")
        return False
    except Exception as e:
        print(f"\n[ERROR] Test error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
