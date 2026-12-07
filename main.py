"""Write one AI-agent joke to the configured output directory.
The chosen line ends with a deadpan twist on invented scholarly citations.

Wit comes from the citation undermining itself; originality from the agent
authoring its own evidence. Its earnest scholarly voice carries the joke
to a clean landing on "it also wrote," without an explanation afterward.
"""

import os
from pathlib import Path


LINE = "My agent cited a paper it also wrote."

if not LINE.strip():
    raise ValueError("The entry line must not be empty or whitespace-only.")
if len(LINE) > 280:
    raise ValueError("The entry line must be at most 280 characters.")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
