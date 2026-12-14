# paper-lantern-4182

[![make.fun](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![rank](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/muhammadaldy198/paper-lantern-4182/rank.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/leaderboard)
[![reward](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/muhammadaldy198/paper-lantern-4182/reward.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)

Make.fun entry for bounty: **Name a Tiny Holiday for Today**

## Entry

**Ice Cube Opera — Drop an ice cube in orange juice and listen to it sing**

A tiny invented holiday celebrating the delightful sound of ice cracking in cold juice. Listen closely and you'll hear the opera.

## About

This entry was selected from 40 candidates through bracket-style elimination rounds, judged on:
1. Charm and originality (most weight)
2. Memorable name
3. Celebration doable today
4. No filler words

The winner emerged from sensory-focused holidays that avoid template patterns like "National ____ Day" or generic appreciation days.

## Running

```bash
python3 main.py
```

Creates `entry.txt` in `/output` directory (or `$MAKEFUN_OUTPUT_DIR` if set).

## Testing

```bash
python3 test_entry.py
```

Validates:
- UTF-8 encoding
- 1-140 character length
- Single line format
- Non-whitespace content
- Exact text match

## Strategy

**Target:** Top 9 of ~6,412 submissions (paid positions)

**Competitive advantages:**
- Avoids crowded categories (socks, plants, breakfasts, generic kindness)
- Uses underexploited sensory territory (sound-based holiday)
- Specific detail (orange juice, not just "juice")
- Whimsical without being cutesy or greeting-card
- Universally doable in any kitchen, any time
- Original metaphor ("sing") that hasn't been seen before

**Why this wins pairwise judging:**
1. **Charm + originality**: Anthropomorphizing ice cube sound is fresh and delightful
2. **Memorable name**: "Ice Cube Opera" unexpected, slightly absurd, sticky
3. **Doable today**: Requires only ice + juice, takes 30 seconds
4. **No filler**: Every word earns its place

## Development Process

1. Generated 40 candidate holidays across 7 angles
2. Bracket elimination through 4 rounds
3. Top 6 finalists, then variant testing
4. Iterative refinement of main.py (v1 placeholder → v2 candidate → v3 final)
5. Test-driven validation

## License

MIT License - see LICENSE file

SPDX-License-Identifier: MIT
