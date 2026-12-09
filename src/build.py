"""Build the static Cloudflare Pages site from templates and verified public data."""
from argparse import ArgumentParser
from html import escape
from commercial import capability, sections, downloads, profiles, profile_markup, client_markup, specs, faqs
from pathlib import Path
from string import Template
import json
import shutil
import re
from urllib.parse import urlencode
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src"
SITE = "https://arshadsonseng.com"
TELEPHONE = "+923151446111"
PHONE_LABEL = "+92 315 1446111"
WHATSAPP = "https://wa.me/" + TELEPHONE.removeprefix("+")
BUSINESS_EMAIL = "info@arshadsonseng.com"
INQUIRY_EMAIL = "contact@arshadsonseng.com"
NAV = {
    "/": ("home", "Home"),
    "/services/": ("services", "Services"),
    "/products/": ("products", "Products"),
    "/facilities/": ("facilities", "Facilities"),
    "/about/": ("about", "About"),
    "/contact/": ("contact", "Contact"),
}


def read(relative):
    return (SOURCE / relative).read_text(encoding="utf-8").strip()


def navigation(route):
    parent = "/" + route.strip("/").split("/")[0] + "/" if route.count("/") > 2 else route
    return "\n".join(
        '<a href="{}"{}>{}</a>'.format(
            path,
            ' aria-current="page"' if path == route else
            ' aria-current="location"' if path == parent else "",
            label,
        )
        for path, (_, label) in NAV.items()
    )


def render_client_list(out, review):
    clients = json.loads(read("clients.json"))
    return "\n".join(
        client_markup(client, out, logo_sources=SOURCE / "client-logos", review=review)
        for client in clients
    )


def template(relative, **data):
    return Template(read(relative)).substitute(**data)


def breadcrumbs(route, label, parent):
    links = [("/", "Home")]
    if parent is not None:
        links.append(parent)
    items = "".join(f'<li><a href="{url}">{name}</a></li>' for url, name in links)
    markup = (
        '<nav class="breadcrumbs wrap" aria-label="Breadcrumb"><ol>'
        + items + f'<li aria-current="page">{escape(label)}</li></ol></nav>'
    )
    schema = {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": index, "name": name, "item": SITE + url}
            for index, (url, name) in enumerate(links + [(route, label)], start=1)
        ],
    }
    return markup, schema


def head(route, metadata, organization, structured=()):
    title = escape(metadata["title"], quote=True)
    description = escape(metadata["description"], quote=True)
    if route == "/404":
        return template("templates/head.html", title=title, description=description,
                        search='<meta name="robots" content="noindex">')
    url = SITE + route
    graph = [
        organization,
        {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/",
         "name": organization["name"], "alternateName": "ASES",
         "publisher": {"@id": organization["@id"]}},
        {"@type": "WebPage", "@id": url + "#webpage", "url": url,
         "name": metadata["title"], "description": metadata["description"],
         "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": organization["@id"]}},
        *metadata.get("services", []), *structured,
    ]
    structured_data = json.dumps({"@context": "https://schema.org", "@graph": graph},
                                 ensure_ascii=True).replace("<", r"\u003c")
    search = f'''<link rel="canonical" href="{escape(url)}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{escape(url)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Arshad Sons Engineering Solutions">
<meta property="og:image" content="{SITE}/assets/ases-logo.webp">
<meta property="og:image:type" content="image/webp">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Arshad Sons Engineering Solutions logo">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{SITE}/assets/ases-logo.webp">
<meta name="twitter:image:alt" content="Arshad Sons Engineering Solutions logo">
<script type="application/ld+json">{structured_data}</script>'''
    return template("templates/head.html", title=title, description=description, search=search)


def write_page(out, route, metadata, organization, content, structured=()):
    page = template(
        "templates/layout.html",
        head=head(route, metadata, organization, structured),
        content=content,
        navigation=navigation(route),
        whatsapp=WHATSAPP,
        telephone=TELEPHONE,
        phone_label=PHONE_LABEL,
        business_email=BUSINESS_EMAIL,
        inquiry_email=INQUIRY_EMAIL,
        profile_links=profile_markup(json.loads(read("commercial.json"))),
    )
    name = "404.html" if route == "/404" else route.lstrip("/") + "index.html"
    destination = out / name
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(page + "\n", encoding="utf-8")


def write_sitemap(out, routes):
    root = ElementTree.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for route, lastmod in routes:
        url = ElementTree.SubElement(root, "url")
        ElementTree.SubElement(url, "loc").text = SITE + route
        if lastmod:
            ElementTree.SubElement(url, "lastmod").text = lastmod
    ElementTree.ElementTree(root).write(out / "sitemap.xml", xml_declaration=True, encoding="utf-8")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n",
                                   encoding="utf-8")


def product_links(products):
    if not products:
        return ""
    links = "".join(
        f'<li><a href="/products/{item["slug"]}/">{escape(item["name"])}</a> '
        f'<span>{escape(item["category"])}</span><p>{escape(item["applications"])}</p></li>'
        for item in products
    )
    return '<section class="section"><div class="wrap"><h2>Component catalogue</h2><ul>' + links + '</ul></div></section>'


def render_product(out, item):
    rows = [(label, item[key]) for label, key in [
        ("Material", "material"), ("Dimensions", "dimensions"), ("Manufacturing process", "process"),
        ("Public drawing reference", "public_drawing_reference"),
    ] if item.get(key)]
    rows += list(item.get("specifications", {}).items())
    specifications = specs(dict(rows))
    image = ""
    if item.get("image"):
        photo = item["image"]
        if not photo["src"].startswith("/assets/") or not (out / photo["src"].lstrip("/")).is_file():
            raise ValueError("Product photographs must be local published assets")
        image = (
            f'<img src="{escape(photo["src"])}" alt="{escape(photo["alt"])}" '
            f'width="{int(photo["width"])}" height="{int(photo["height"])}">'
        )
    return template("templates/product.html", category=escape(item["category"]),
                    name=escape(item["name"]), applications=escape(item["applications"]),
                    specifications=specifications, image=image,
                    rfq=escape("/contact/?" + urlencode({"product": item["name"]}), quote=True))


def build(review_client_logos=False):
    out = ROOT / ("dist-client-review" if review_client_logos else "dist")
    if (ROOT / "public/assets/clients").exists():
        raise ValueError("Store client logos under src/client-logos so only selected files are copied")
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(ROOT / "public", out)
    metadata = json.loads(read("metadata.json"))
    organization = json.loads(read("organization.json"))
    commercial = json.loads(read("commercial.json"))
    official = profiles(commercial)
    if official:
        organization["sameAs"] = [url for _, url in official]
    organization["telephone"] = TELEPHONE
    organization["email"] = BUSINESS_EMAIL
    organization["contactPoint"] = {
        "@type": "ContactPoint",
        "contactType": "customer service",
        "email": INQUIRY_EMAIL,
    }
    services = json.loads(read("services.json"))
    products = [item for item in json.loads(read("products.json")) if item.get("approved_for_publication") is True]
    slugs = [item["slug"] for item in products]
    if len(set(slugs)) != len(slugs) or any(not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) for slug in slugs):
        raise ValueError("Published product slugs must be unique lowercase URL slugs")

    clients = render_client_list(out, review_client_logos)
    review_notice = (
        '<p class="client-review-notice">Logo candidates for review. Publication approval pending.</p>'
        if review_client_logos else ""
    )
    routes = {path: slug for path, (slug, _) in NAV.items()} | {"/404": "404"}
    for route, slug in routes.items():
        content = template(
            f"pages/{slug}.html",
            clients=clients,
            client_review_notice=review_notice,
            service_sections="\n".join(read(f"templates/services/{key}.html") for key in services),
            catalogue=product_links(products),
            whatsapp=WHATSAPP,
            telephone=TELEPHONE,
            phone_label=PHONE_LABEL,
            business_email=BUSINESS_EMAIL,
            inquiry_email=INQUIRY_EMAIL,
            commercial_sections=sections(commercial),
            company_downloads=downloads(commercial, out),
            contact_profiles=profile_markup(commercial, contact=True),
        )
        structured = ()
        if route not in {"/", "/404"}:
            crumb, schema = breadcrumbs(route, NAV[route][1], None)
            content = crumb + content
            structured = (schema,)
        write_page(out, route, metadata[slug], organization, content, structured)

    for slug, service in services.items():
        route = f"/services/{slug}/"
        label = service["name"]
        crumb, crumb_schema = breadcrumbs(route, label, ("/services/", "Services"))
        body = template("templates/service.html", heading=escape(service["heading"]),
                        summary=escape(service["summary"]), requirements=escape(service["requirements"]),
                        image=service["image"], rfq=escape(service["rfq"]),
                        tip=escape(service["tip"]), inquiry_email=INQUIRY_EMAIL)
        body += capability(commercial, slug) + faqs(slug)
        schema = {"@type": "Service", "@id": SITE + route + "#service",
                  "name": label, "url": SITE + route,
                  "description": service["summary"], "provider": {"@id": organization["@id"]},
                  "areaServed": {"@type": "City", "name": "Lahore"}}
        write_page(out, route, service,
                   organization, crumb + body, (schema, crumb_schema))

    for item in products:
        route = f'/products/{item["slug"]}/'
        crumb, schema = breadcrumbs(route, item["name"], ("/products/", "Products"))
        write_page(out, route, {"title": item["name"] + " | ASES", "description": item["applications"]},
                   organization, crumb + render_product(out, item), (schema,))

    write_sitemap(out, [
        *((route, metadata[slug].get("lastmod")) for route, (slug, _) in NAV.items()),
        *((f"/services/{slug}/", data.get("lastmod")) for slug, data in services.items()),
        *((f'/products/{item["slug"]}/', item.get("lastmod")) for item in products),
    ])


if __name__ == "__main__":
    parser = ArgumentParser(description="Build the ASES static website")
    parser.add_argument("--review-client-logos", action="store_true",
                        help="Build verified, unapproved candidates for the private review only")
    args = parser.parse_args()
    build(review_client_logos=args.review_client_logos)
