#!/usr/bin/env python3
"""Generates index.html (English) and es/index.html (Spanish) from src/.

Text is written as [[English||Español]] in src/index.html; code samples live in
src/snippets/. Uses only the standard library: python3 build.py
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).parent
REPO = "https://github.com/geoform-io/terraform-provider-geoserver"
REGISTRY = "https://registry.terraform.io/providers/geoform-io/geoserver/latest"

# (group, resources in Terraform and the CLI, resources only in Terraform)
RESOURCES = [
    ("[[Workspaces and vector data||Workspaces y datos vectoriales]]",
     ["workspace", "postgis_datastore", "geopackage_datastore", "shapefile_datastore",
      "shapefile_directory_datastore", "featuretype"], ["postgis_jndi_datastore", "sql_view"]),
    ("[[Raster data||Datos ráster]]", ["geotiff_coveragestore", "coverage"], ["imagemosaic_coveragestore"]),
    ("[[Remote WMS and WFS||WMS y WFS remotos]]", [], ["wms_store", "wms_layer", "wfs_datastore"]),
    ("[[Styles and layer groups||Estilos y grupos de capas]]", ["style", "layer_group"], ["style_asset"]),
    ("[[Services and tile cache||Servicios y caché de teselas]]", [],
     ["wms_settings", "wfs_settings", "wcs_settings", "gwc_layer", "gwc_gridset"]),
    ("[[Security||Seguridad]]", ["security_role", "security_user", "security_layer_rule"],
     ["security_group", "security_service_rule", "security_catalog_mode"]),
]
BOTH, ONLY = "[[Terraform and CLI||Terraform y CLI]]", "[[Terraform only||Solo Terraform]]"


def resources():
    def links(names):
        return "".join(f'<a href="{REPO}/blob/main/docs/resources/{n}.md"><code>{n}</code></a>' for n in names)
    rows = "".join(
        f'<tr><th scope="row">{g}</th><td data-l="{BOTH}">{links(a)}</td><td data-l="{ONLY}">{links(b)}</td></tr>\n'
        for g, a, b in RESOURCES)
    return (f'<table class="res"><thead><tr><th scope="col">[[Area||Área]]</th><th scope="col">{BOTH}</th>'
            f'<th scope="col">{ONLY}</th></tr></thead><tbody>\n{rows}</tbody></table>')


def highlight(path):
    out = []
    for line in path.read_text().rstrip().split("\n"):
        s = html.escape(line, quote=False)
        if path.suffix == ".term":
            if s.startswith("$ "):
                s = f'<span class="p">{s}</span>'
            elif s.startswith("~") or "error:" in s:
                s = f'<span class="w">{s}</span>'
        else:
            code, mark, comment = re.match(r"(.*?)(?:(#)(.*))?$", s).groups()
            code = re.sub(r'("[^"]*")', r'<span class="s">\1</span>', code)
            code = re.sub(r"^(\s*(?:- )?)([\w-]+)(?=\s*[:={]|\s+<span)", r'\1<span class="k">\2</span>', code)
            s = code + (f'<span class="c">#{comment}</span>' if mark else "")
        out.append(s)
    return '<pre tabindex="0"><code>' + "\n".join(out) + "</code></pre>"


def main():
    page = (ROOT / "src/index.html").read_text()
    page = page.replace("{stack}", (ROOT / "src/stack.svg").read_text().strip())
    page = page.replace("{resources}", resources())
    for f in (ROOT / "src/snippets").iterdir():
        page = page.replace("{" + f.name + "}", highlight(f))
    page = page.replace("{repo}", REPO).replace("{registry}", REGISTRY)
    for i, (target, root) in enumerate([("index.html", ""), ("es/index.html", "../")]):
        text = re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", lambda m: m.group(i + 1), page, flags=re.S)
        out = ROOT / target
        out.parent.mkdir(exist_ok=True)
        out.write_text(text.replace("{root}", root))


if __name__ == "__main__":
    main()
