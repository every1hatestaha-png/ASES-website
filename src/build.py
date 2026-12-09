"""Build the static Cloudflare Pages site from editable HTML and public assets."""
from pathlib import Path
from string import Template
import shutil

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src"
OUT = ROOT / "dist"
ROUTES = {
    "/": "home",
    "/services/": "services",
    "/products/": "products",
    "/facilities/": "facilities",
    "/about/": "about",
    "/contact/": "contact",
    "/404": "404",
}


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "public", OUT)
    layout = Template((SOURCE / "templates/layout.html").read_text(encoding="utf-8"))
    for route, slug in ROUTES.items():
        head = (SOURCE / "heads" / f"{slug}.html").read_text(encoding="utf-8").rstrip("\n")
        content = (SOURCE / "pages" / f"{slug}.html").read_text(encoding="utf-8").rstrip("\n")
        page = layout.substitute(head=head, content=content)
        if slug != "404":
            link = f'<a href="{route}">'
            head_start = page.index("<header")
            head_end = page.index("</header>")
            foot_start = page.index("<footer")
            current_link = f'<a href="{route}" aria-current="page">'
            page = (
                page[:head_start]
                + page[head_start:head_end].replace(link, current_link)
                + page[head_end:foot_start]
                + page[foot_start:].replace(link, current_link)
            )
        target = OUT / ("404.html" if slug == "404" else route.strip("/") + "/index.html").lstrip("/")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build()
