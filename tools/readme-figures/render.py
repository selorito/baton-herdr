"""Render the README figures: figures.html -> docs/assets/readme/<name>-<theme>.webp.

Run with `just readme-figures`. Every figure is drawn once per GitHub theme.
"""

from __future__ import annotations

import io
from pathlib import Path

from PIL import Image  # type: ignore[import-not-found]
from playwright.sync_api import sync_playwright  # type: ignore[import-not-found]

HERE = Path(__file__).parent
OUT = HERE.parents[1] / "docs" / "assets" / "readme"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1240, "height": 900}, device_scale_factor=2)
        page.goto((HERE / "figures.html").as_uri())
        for theme in ("light", "dark"):
            page.evaluate("theme => { document.documentElement.dataset.theme = theme }", theme)
            page.evaluate("document.fonts.ready.then(() => null)")
            for figure in page.query_selector_all("figure"):
                name = figure.get_attribute("id")
                shot = Image.open(io.BytesIO(figure.screenshot()))
                shot.convert("RGB").save(OUT / f"{name}-{theme}.webp", quality=90, method=6)
        browser.close()


if __name__ == "__main__":
    main()
