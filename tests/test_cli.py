import pytest

from calculator.cli import main, run


@pytest.mark.parametrize(
    ("argv", "expected"),
    [
        (["calc", "add", "2", "3"], "5.0"),
        (["calc", "divide", "3", "2"], "1.5"),
        (["stats", "mean", "1", "2", "3", "4"], "2.5"),
        (["stats", "std-dev", "2", "4", "4", "4", "5", "5", "7", "9"], "2.0"),
        (["text", "reverse", "abc"], "cba"),
        (["text", "is-palindrome", "A man, a plan, a canal: Panama"], "True"),
        (["text", "word-count", "hello world"], "2"),
        (["text", "capitalize-words", "hello world"], "Hello World"),
    ],
)
def test_run(argv, expected):
    assert run(argv) == expected


def test_main_prints_result(capsys):
    assert main(["calc", "multiply", "4", "3"]) == 0
    assert capsys.readouterr().out.strip() == "12.0"


def test_main_reports_error(capsys):
    assert main(["calc", "divide", "1", "0"]) == 1
    assert "error:" in capsys.readouterr().out


def test_unknown_operation_exits():
    with pytest.raises(SystemExit):
        run(["calc", "modulo", "1", "2"])
