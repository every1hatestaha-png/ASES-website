"""Approval-gate unit tests; fixtures are synthetic and never published."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from commercial import approved, capability, sections, downloads, profiles, client_markup, specs, faqs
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
    assert client_markup({"name":"Example","logo":{"approved_for_publication":False}},out)=="<li>Example</li>"
    try:
        client_markup({"name":"Example","logo":{"approved_for_publication":True}},out)
    except ValueError: pass
    else: raise AssertionError("Unverified logo accepted")
    data["profiles"]=[{"platform":"LinkedIn","url":"https://example.com/company/fake","approved_for_publication":True}]
    try: profiles(data)
    except ValueError: pass
    else: raise AssertionError("Invalid profile accepted")
print("Commercial approval, escaping, asset and profile checks passed.")
