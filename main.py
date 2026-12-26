"""One-Line Recipe for the Perfect Pancakes.

Deterministic bounty entry that writes a single-line, single-sentence recipe
(<= 200 characters, no trailing newline) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default: /output/entry.txt).

Recipe choices and culinary rationale:
- Flour-to-liquid ratio: 2 cups all-purpose flour to 2 cups cultured buttermilk
  (classic 1:1 ratio yielding ~8 thick, tender pancakes with whole-unit measures).
- Leavening + acid: 2 tsp double-acting baking powder for griddle heat lift
  paired with 1 tsp baking soda to neutralize the lactic acid in 2 cups of
  buttermilk, giving immediate micro-aeration, tender crumb, and rich browning.
- Seasoning & balance: 2 tbsp sugar for Maillard caramelization and balanced
  tang, plus 1 tsp salt to sharpen flavor.
- Resting time & heat: 10 minutes lets flour hydrate, relaxes gluten, and lets
  soda + buttermilk pre-aerate the batter before hitting a 375F griddle; flip
  as surface bubbles pop.
- Signature trick: Separate the 2 eggs—stir the yolks with 4 tbsp nutty
  browned butter into the dry ingredients, rest 10 minutes, and fold the
  stiff-peaked egg whites in *after* resting so the meringue loft never
  deflates before cooking.
"""

from __future__ import annotations

import os
from pathlib import Path

MAX_CHARS: int = 200

RECIPE_LINE: str = (
    "Stir 2 cups buttermilk, 2 yolks, 4 tbsp browned butter into 2 cups flour, "
    "2 tbsp sugar, 2 tsp baking powder, 1 tsp soda, 1 tsp salt; rest 10 min, "
    "fold stiff whites, cook at 375F, flip as bubbles pop."
)


def validate_recipe(line: str) -> bytes:
    """Strictly validate the recipe constant and return its UTF-8 payload."""
    assert isinstance(line, str), "Recipe must be a string"
    assert 1 <= len(line) <= MAX_CHARS, f"Expected 1-{MAX_CHARS} chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "Recipe must be a single line"
    assert line.isascii(), "Recipe must be pure ASCII"
    assert all(32 <= ord(ch) <= 126 for ch in line), "Recipe must contain printable ASCII only"
    assert line == line.strip(), "Recipe must not have leading or trailing whitespace"
    assert "  " not in line, "Recipe must not contain consecutive spaces"
    assert line[0].isupper(), "Recipe sentence must start with a capital letter"
    assert line.endswith("."), "Recipe must end with a single period"
    assert line.count(".") == 1, "Recipe must be a single sentence with exactly one period"
    assert "?" not in line and "!" not in line, "Recipe must contain exactly one sentence"
    payload = line.encode("utf-8")
    assert len(payload) == len(line) <= MAX_CHARS, "UTF-8 payload exceeds byte budget"
    return payload


def get_output_path() -> Path:
    """Resolve the destination file path from MAKEFUN_OUTPUT_DIR."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    return Path(output_dir) / "entry.txt"


def main() -> None:
    """Validate and write the winning recipe line as UTF-8 with no trailing newline."""
    payload = validate_recipe(RECIPE_LINE)
    output_path = get_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    bytes_written = output_path.write_bytes(payload)
    assert bytes_written == len(payload), (
        f"Short write: expected {len(payload)} bytes, wrote {bytes_written}"
    )


if __name__ == "__main__":
    main()
