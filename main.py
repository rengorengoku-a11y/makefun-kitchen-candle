"""Write the Kitchen Candle recipe entry to entry.txt."""

import os
from pathlib import Path

ENTRY = """Mahogany Teakwood-inspired candle (original blend, public notes only)
Yield 200g, 240ml/75mm-dia jar: soy wax 182g + fragrance 18g =200g (9% load): rich mahogany 7g, black teakwood 6g, dark oak 3g, frosted lavender 2g. Wick CD-12 cotton, tab glued center.
1. Melt wax in double boiler to 75°C. Check: clear, no flakes/smoke.
2. Cool to 65°C, add fragrance, stir slowly 2min. Check: uniform, warm wood first, lavender last, no oil beads.
3. Cool to 55°C, pour slowly down side; tap jar 10x. Check: level top, wick centered; clip wick straight.
4. Set 24h undisturbed, lid on. Check: smooth top, faint cold throw.
Cure 14 days: smell day 7 (wood sharper), day 14 (lavender rounded); first burn day 14 for 2h, melt pool to edge by ~1h, recheck at 2h.
Safety: trim wick to 5mm before each burn; never unattended, near drafts/flammables, or >4h; stop with 10mm wax left.
Fixes: weak throw→cure 7 more days; sinkhole→poke 3 holes, heat-gun top 10s; tunneling→foil tent 30min next burn."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
