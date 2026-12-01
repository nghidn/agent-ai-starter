from agent_ai_starter.cli import main


def test_main_greets_name(capsys) -> None:
    assert main(["Ada"]) == 0
    assert capsys.readouterr().out == "Hello, Ada!\n"


def test_main_uses_default_name(capsys) -> None:
    assert main([]) == 0
    assert capsys.readouterr().out == "Hello, world!\n"
