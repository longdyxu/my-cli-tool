from my_cli_tool.cli import main


def test_main_returns_zero() -> None:
    assert main([]) == 0
