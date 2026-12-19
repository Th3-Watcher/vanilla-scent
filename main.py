"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """Top notes: freshly ground arabica and self-regard. Heart: warm vanilla and unread magazines. Base: the quiet dignity of a Sunday that owes nothing to anyone."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
