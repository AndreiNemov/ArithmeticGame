"""tests for Argame. pytest test_argame.py -v"""
import json
import pytest
from argame import Argame


def test_name_setter_rejects_digits():
    g = Argame("Alice", "stats_test1.json")
    with pytest.raises(ValueError):
        g.name = "Bob2"


def test_name_setter_rejects_empty():
    g = Argame("Alice", "stats_test2.json")
    with pytest.raises(ValueError):
        g.name = ""


def test_file_setter_rejects_empty():
    with pytest.raises(ValueError):
        Argame("Alice", "")


def test_highscore_saved_and_updated(tmp_path):
    statfile = tmp_path / "stats.json"

    g = Argame("Alice", str(statfile))
    g._count = 15
    g._update_highscore()
    with open(statfile, encoding="utf-8") as f:
        assert json.load(f)["Alice"] == 15

    g2 = Argame("Alice", str(statfile))
    g2._count = 20
    g2._update_highscore()
    with open(statfile, encoding="utf-8") as f:
        assert json.load(f)["Alice"] == 20

    g3 = Argame("Alice", str(statfile))
    g3._count = 5
    g3._update_highscore()
    with open(statfile, encoding="utf-8") as f:
        assert json.load(f)["Alice"] == 20  


def test_average_time_empty():
    g = Argame("Alice", "stats_test3.json")
    assert g.average_time == 0.0


def test_generate_question_no_division_by_zero():
    for _ in range(200):
        num1, symbol, num2, result = Argame._generate_question()
        if symbol == "//":
            assert num2 != 0
