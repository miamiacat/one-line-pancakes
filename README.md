# One-Line Recipe for the Perfect Pancakes

[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/miamiacat/one-line-pancakes/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/miamiacat/one-line-pancakes/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)

A deterministic Python 3.13 (standard library only, no network) entry for the **"One-Line Recipe for the Perfect Pancakes"** bounty. Running `main.py` validates and writes a single-line, single-sentence, 199-character pancake recipe (UTF-8, no trailing newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

## The Line (199 characters)

> Stir 2 cups buttermilk, 2 yolks, 4 tbsp browned butter into 2 cups flour, 2 tbsp sugar, 2 tsp baking powder, 1 tsp soda, 1 tsp salt; rest 10 min, fold stiff whites, cook at 375F, flip as bubbles pop.

## How to Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/pancake-out python3 main.py
cat /tmp/pancake-out/entry.txt
```

If `MAKEFUN_OUTPUT_DIR` is unset or blank, output defaults to `/output/entry.txt`. The output directory is created automatically if it does not exist.

## Why It Should Win

- **100% cookable as written:** Every ingredient has a realistic, internally consistent whole-unit measurement scaled to a classic 2-cup family batch (~8 pancakes)—no fractions to eyeball, no missing essentials, and clear wet-into-dry execution order.
- **Every technical pancake cue packed cleanly into one sentence:**
  - **Flour-to-liquid ratio:** 2 cups all-purpose flour to 2 cups cultured buttermilk (classic 1:1 ratio).
  - **Double leavening + acid:** 2 tsp baking powder (griddle heat lift) plus 1 tsp baking soda calibrated to neutralize the lactic acid in 2 cups of buttermilk for tender crumb, micro-bubbles, and rich browning.
  - **Resting time:** 10 minutes so starches hydrate, gluten relaxes, and soda + buttermilk pre-aerate the batter.
  - **Pan heat & flip cue:** Exact `375F` griddle temperature and the classic visual cue (`flip as bubbles pop`).
- **A genuinely memorable, zero-exotic-ingredient trick:** Separating the 2 eggs and folding in stiff-peaked whites *after* the 10-minute rest gives soufflé-like height without deflating during hydration, while browning the 4 tbsp butter you already need infuses toasted hazelnut-caramel aroma throughout the crumb (and naturally implies melted butter without spending an extra word).
- **Zero padding, strict validation:** 199 pure-ASCII bytes, single declarative sentence with one final period, verified by strict runtime assertions in `main.py`. Candidate exploration and scoring are documented in [CANDIDATES.md](CANDIDATES.md).
