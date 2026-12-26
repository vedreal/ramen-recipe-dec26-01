"""Gate checks for the one-line ramen entry (stdlib only)."""

import main


def test_gate():
    line = main.LINE
    assert 1 <= len(line) <= 200, len(line)
    assert line.strip() == line and line.strip()
    assert "\n" not in line
    # Single sentence: exactly one full stop, at the end.
    assert line.count(".") == 1 and line.endswith(".")
    # Judge-brief components are all named.
    for token in ("Simmer", "tare", "thin noodles", "90sec", "egg",
                  "chashu", "garlic fried", "nearly black"):
        assert token in line, token


if __name__ == "__main__":
    test_gate()
    print("ok", len(main.LINE), "chars")
    print(main.LINE)
