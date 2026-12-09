"""Render only explicitly approved public commercial content. Never store drafts here."""
from html import escape
from urllib.parse import urlsplit
import re
from shutil import copyfile

def approved(items):
    return [item for item in items if item.get("approved_for_publication") is True]

def local_asset(path, out, pattern):
    if not re.fullmatch(pattern, path) or not (out / path.lstrip("/")).is_file():
        raise ValueError("Approved asset missing or invalid: " + path)
    return escape(path, quote=True)

def specs(rows):
    if not rows:
        return ""
    return '<dl class="spec-list">' + "".join(f"<dt>{escape(k)}</dt><dd>{escape(v)}</dd>" for k,v in rows.items() if v) + "</dl>"

def capability(data, slug):
    record = data["capabilities"].get(slug, {})
    if record.get("approved_for_publication") is not True or not record.get("specifications"):
        return ""
    return '<section class="section surface"><div class="wrap"><h2>Manufacturing capabilities</h2>' + specs(record["specifications"]) + '</div></section>'

def sections(data):
    output = []
    for key, heading in [("industries","Industries served"),("workflow","Manufacturing workflow"),("quality","Quality assurance")]:
        records = approved(data[key])
        if records:
            tag = "ol" if key == "workflow" else "ul"
            cards = "".join(f'<li><h3>{escape(r["title"])}</h3><p>{escape(r["description"])}</p></li>' for r in records)
            output.append(f'<section class="section surface"><div class="wrap"><h2>{heading}</h2><{tag} class="commercial-list">{cards}</{tag}></div></section>')
    return "".join(output)

def downloads(data, out):
    links = []
    for item in approved(data["downloads"]):
        path = local_asset(item["path"], out, r"/assets/downloads/[A-Za-z0-9_-]+\.pdf")
        links.append(f'<a class="button outline" href="{path}" download>{escape(item["title"])} (PDF)</a>')
    return '<section class="section"><div class="wrap"><h2>Company documents</h2><div class="actions">' + "".join(links) + '</div></div></section>' if links else ""

def profiles(data):
    links = []
    for item in approved(data["profiles"]):
        url = urlsplit(item["url"])
        platform = item["platform"]
        if url.scheme != "https" or url.username or url.password:
            raise ValueError("Invalid profile URL")
        if platform == "LinkedIn":
            valid = url.hostname in {"www.linkedin.com","linkedin.com"} and url.path.startswith("/company/")
        elif platform == "Google Business Profile":
            valid = (url.hostname in {"maps.app.goo.gl","g.page"} and len(url.path)>1) or (url.hostname in {"www.google.com","google.com"} and url.path.startswith("/maps/"))
        else:
            valid = False
        if not valid:
            raise ValueError("Invalid official profile")
        links.append((platform, item["url"]))
    return links


def profile_markup(data, contact=False):
    """Render approved profile links; the icon is decorative and the label is accessible."""
    links = []
    for platform, url in profiles(data):
        icon = ""
        if platform == "LinkedIn":
            icon = '<svg aria-hidden="true" focusable="false" width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M20.45 2H3.55A1.55 1.55 0 0 0 2 3.55v16.9A1.55 1.55 0 0 0 3.55 22h16.9A1.55 1.55 0 0 0 22 20.45V3.55A1.55 1.55 0 0 0 20.45 2ZM8 19H5V9h3v10ZM6.5 7.7a1.74 1.74 0 1 1 0-3.48 1.74 1.74 0 0 1 0 3.48ZM19 19h-3v-5.1c0-1.4-.5-2.1-1.6-2.1-1.3 0-1.9.9-1.9 2.1V19h-3V9h2.9v1.4A3.4 3.4 0 0 1 15.4 8.8c2.1 0 3.6 1.2 3.6 4.1V19Z"/></svg> '
        cls = 'button outline' if contact else 'social-profile'
        label = f"ASES on {platform}"
        links.append(f'<a class="{cls}" href="{escape(url, quote=True)}" aria-label="{escape(label, quote=True)}">{icon}{escape(platform)}</a>')
    return "\n".join(links)


CLIENT_LOGO_PATH = r"/assets/clients/[A-Za-z0-9_-]+\.(?:svg|webp|png)"


def client_markup(client, out, *, logo_sources=None, review=False):
    name = escape(client["name"])
    logo = client.get("logo", {})
    permission = logo.get("permission", {})
    published = logo.get("approved_for_publication") is True
    candidate = (
        review
        and logo.get("identity_verified") is True
        and permission.get("status") == "pending"
    )
    if not published and not candidate:
        return f'<li><span class="client-name">{name}</span></li>'

    if published and (permission.get("status") != "approved" or not permission.get("reference")):
        raise ValueError("Published client logos require documented permission")
    source = urlsplit(logo.get("source", ""))
    if (logo.get("identity_verified") is not True or not logo.get("verified_name")
            or source.scheme != "https" or not source.hostname or logo.get("transparent") is not True):
        raise ValueError("Client logos require a verified identity, source and transparent image")
    path = logo["src"]
    if not re.fullmatch(CLIENT_LOGO_PATH, path):
        raise ValueError("Invalid client logo path")
    width, height = int(logo["width"]), int(logo["height"])
    if min(width, height) <= 0:
        raise ValueError("Invalid logo dimensions")
    if logo_sources is not None:
        destination = out / path.lstrip("/")
        directory = "approved" if published else "pending"
        source_file = logo_sources / directory / destination.name
        if not source_file.is_file():
            raise ValueError(f"Client logo source file is missing: {source_file.name}")
        destination.parent.mkdir(parents=True, exist_ok=True)
        copyfile(source_file, destination)
    path = local_asset(path, out, CLIENT_LOGO_PATH)
    identity = escape(logo["verified_name"], quote=True)
    caption = f'<span class="client-review-label" aria-hidden="true">{identity}</span>' if candidate else ""
    return (f'<li><img class="client-logo" src="{path}" alt="{identity} logo"'
            f' width="{width}" height="{height}" loading="lazy" decoding="async">{caption}</li>')


FAQ = {
 "cnc-machining": [("What should a machining RFQ include?", "Provide material grade, drawing revision, critical dimensions, tolerances and quantity. Confirm feasibility before ordering."),("Can I request a specific tolerance?", "Include it in your request. Do not assume a tolerance is available until the team confirms it.")],
 "fabrication": [("What information is needed for fabrication?", "Include material, overall dimensions, joining or finish requirements and quantity."),("Can I specify a surface finish?", "Include the finish and acceptance criteria in your RFQ for review.")],
 "mechanical-works": [("What should I describe about the assembly?", "Include its function, interfaces, operating conditions and any drawings that can be shared."),("Can I discuss a replacement component?", "Provide its application and reference information so feasibility can be discussed.")],
 "engineering-solutions": [("What should an engineering inquiry include?", "Explain the manufacturing problem, desired outcome, constraints, quantity and delivery needs."),("What if the specification is incomplete?", "Identify unknown requirements and discuss them before agreeing scope.")],
}

def faqs(slug):
    entries = FAQ.get(slug, [])
    return '<section class="section"><div class="wrap"><h2>Frequently asked questions</h2><div class="faq-list">' + "".join(f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q,a in entries) + '</div></div></section>' if entries else ""
