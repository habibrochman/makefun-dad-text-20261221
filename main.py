"""Text from dad: borrowed toolbox, hamster Kevin pays rent.
Helium candidate adopted and polished; DeepSeek rate-limited."""
import os

LINE = (
    "Your sister borrowed my 3-tier toolbox on Tuesday. It came back "
    "holding four spoons and a hamster named Kevin. Kevin pays rent."
)


# Mock Judge revision: name+number+object, twist last, deadpan dad.
def emit():
    assert 110 <= len(LINE) <= 160
    assert "\n" not in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    emit()
