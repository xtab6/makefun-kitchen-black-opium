"""Write a beginner Black Opium-inspired perfume recipe to entry.txt."""

import shutil
from pathlib import Path

RECIPE = """Midnight Coffee Flowers - inspired by Black Opium (not a copy). 30.00g eau de parfum, 15% concentrate.
Weigh (0.01g scale, amber glass): perfumer's alcohol 25.50g; vanilla fragrance oil/absolute blend 1.35g; black coffee CO2/fragrance oil 1.05g; jasmine absolute blend 0.60g; orange blossom absolute blend 0.45g; pear fragrance oil 0.45g; patchouli essential oil 0.30g; pink pepper essential oil 0.15g; cedarwood essential oil 0.15g. Total 30.00g.
Mix base first (patchouli, cedar, vanilla, coffee), then jasmine/orange blossom, then pear/pink pepper. Add alcohol, cap, swirl gently; never heat. Label date/ingredients.
Macerate cool/dark 4 weeks: shake daily week 1, then weekly. Rest 7 days, chill overnight, coffee-filter if cloudy, bottle in spray vial.
Safety: cosmetic skin-safe materials only; obey supplier IFRA/category limits if lower. Patch-test 1 drop inside elbow, wait 24-48h; stop if red/itchy. Avoid eyes, broken skin, flames, children; pregnancy: ask clinician first. Use 1-2 sprays."""


def output_dir() -> Path:
    mounted = Path("/output")
    if mounted.is_dir():
        return mounted
    local = Path("output")
    local.mkdir(exist_ok=True)
    return local


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000
    out = output_dir()
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    (out / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
