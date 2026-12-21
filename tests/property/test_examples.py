import ast
from pathlib import Path


def test_example_script_naming_and_syntax():
    root = Path(__file__).resolve().parents[2]
    example_dirs = [
        path
        for path in (root / "examples", root / "example")
        if path.is_dir()
    ]
    assert example_dirs
    for example_dir in example_dirs:
        names = {path.name for path in example_dir.glob("*.py")}
        assert "exmple.py" not in names
        assert "example.py" in names
        ast.parse((example_dir / "example.py").read_text())
