"""Approval-gate unit tests; fixtures are synthetic and never published."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from commercial import approved, capability, sections, downloads, profiles, profile_markup, client_markup, specs, faqs
data = {"capabilities":{}, "industries":[], "workflow":[], "quality":[], "downloads":[], "profiles":[]}
assert not sections(data) and not capability(data,"cnc-machining") and not profiles(data)
assert not approved([{"approved_for_publication":False},{"approved_for_publication":"true"}])
data["quality"]=[{"title":"PRIVATE","description":"PRIVATE"}]
assert not sections(data)
data["capabilities"]["cnc-machining"]={"approved_for_publication":True,"specifications":{"Test":"<fixture>"}}
assert "&lt;fixture&gt;" in capability(data,"cnc-machining")
assert not specs({})
assert "Frequently asked questions" in faqs("fabrication")
with TemporaryDirectory() as tmp:
    out=Path(tmp)
    assert not downloads(data,out)
    assert client_markup({"name":"Example","logo":{"approved_for_publication":False}},out)=='<li><span class="client-name">Example</span></li>'
    try:
        client_markup({"name":"Example","logo":{"approved_for_publication":True}},out)
    except ValueError: pass
    else: raise AssertionError("Unverified logo accepted")
    data["profiles"]=[{"platform":"LinkedIn","url":"https://example.com/company/fake","approved_for_publication":True}]
    try: profiles(data)
    except ValueError: pass
    else: raise AssertionError("Invalid profile accepted")
print("Commercial approval, escaping, asset and profile checks passed.")

url = "https://www.linkedin.com/company/147090677/"
data["profiles"] = [{"platform":"LinkedIn","url":url,"approved_for_publication":False}]
assert not profile_markup(data)
data["profiles"][0]["approved_for_publication"] = True
for contact in (False, True):
    markup = profile_markup(data, contact=contact)
    assert url in markup and 'aria-label="ASES on LinkedIn"' in markup and 'aria-hidden="true"' in markup
print("LinkedIn approval and accessible markup passed.")

# Confirm that a verified candidate is copied only to the review output.
with TemporaryDirectory() as tmp:
    root = Path(tmp)
    sources = root / "logos"
    (sources / "pending").mkdir(parents=True)
    (sources / "pending" / "example.png").write_bytes(b"synthetic asset")
    client = {"name": "Example & Sons", "logo": {
        "identity_verified": True, "verified_name": "Example & Sons Ltd.",
        "source": "https://example.com/logo.png", "src": "/assets/clients/example.png",
        "permission": {"status": "pending"}, "approved_for_publication": False,
        "transparent": True, "width": 100, "height": 50,
    }}
    public, review = root / "public", root / "review"
    assert "Example &amp; Sons" in client_markup(client, public, logo_sources=sources)
    assert not public.exists()
    markup = client_markup(client, review, logo_sources=sources, review=True)
    assert 'alt="Example &amp; Sons Ltd. logo"' in markup
    assert (review / "assets/clients/example.png").is_file()
    client["logo"]["approved_for_publication"] = True
    try:
        client_markup(client, public, logo_sources=sources)
    except ValueError:
        assert not public.exists()
    else:
        raise AssertionError("Pending permission accepted in the public build")
    client["logo"]["permission"] = {"status": "approved", "reference": "synthetic written approval"}
    (sources / "approved").mkdir()
    (sources / "approved" / "example.png").write_bytes(b"approved asset")
    assert 'class="client-logo"' in client_markup(client, public, logo_sources=sources)
    assert (public / "assets/clients/example.png").read_bytes() == b"approved asset"
print("Client logo review, publication permission and output isolation passed.")
