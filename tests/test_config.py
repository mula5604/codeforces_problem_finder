from problem_finder import config
from pathlib import Path

def test_save_handle():

    test_path = Path("test_config_save.txt")
    config.save_handle("TestTester",handle_file=test_path)

    assert test_path.read_text() == "TestTester"

def test_read_handle():
    test_path = Path("test_config_read.txt")
    config.save_handle("TestTester",handle_file=test_path)

    assert config.read_handle(handle_file=test_path) == "TestTester"