"""Contribute the frozen legacy UnoCSS snapshot as a Notist output file."""

from pathlib import Path
from site_extension import serve


def prepare(request):
    if request.get("version") != 2 or request.get("event") not in {"before_compile", "before_template"}:
        raise ValueError("unsupported Site extension protocol")
    if request["event"] == "before_compile":
        return {}
    root = Path(request["root"])
    source = root / "site/styles/uno.css"
    files = request.get("files") or {}
    files["css/uno.css"] = {"text": source.read_text()}  # Missing source must fail, never reuse stale CSS.
    return {"files": files}


if __name__ == "__main__":
    serve(prepare)
