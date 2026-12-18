#!/usr/bin/env python3
"""Check Shopify JSON templates against the theme's section schemas.

`shopify theme check` doesn't look inside template JSON, so this catches the
mistakes it misses: unknown section or block types, unknown settings, select
values that aren't options, numbers outside a range's min/max, and colour
schemes that don't exist.

Usage, from the theme folder:
    python3 path/to/check_templates.py templates/page.my-page.json [more.json ...]

Exits 1 if it finds a problem, 0 if everything checks out.
"""
import json
import re
import sys
from pathlib import Path


def load_json(path):
    text = Path(path).read_text(encoding="utf-8")
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)  # Shopify's header comment
    return json.loads(text)


def section_schema(theme, section_type):
    liquid = theme / "sections" / f"{section_type}.liquid"
    if not liquid.exists():
        return None
    match = re.search(r"{%-?\s*schema\s*-?%}(.*?){%-?\s*endschema\s*-?%}",
                      liquid.read_text(encoding="utf-8"), flags=re.S)
    return json.loads(match.group(1)) if match else {}


def colour_schemes(theme):
    data_path = theme / "config" / "settings_data.json"
    if not data_path.exists():
        return None
    data = load_json(data_path)
    current = data.get("current")
    if isinstance(current, str):
        current = data.get("presets", {}).get(current, {})
    return set((current or {}).get("color_schemes", {}).keys()) or None


def check_settings(where, values, definitions, schemes, problems):
    defs = {d["id"]: d for d in definitions if "id" in d}
    for key, value in (values or {}).items():
        d = defs.get(key)
        if d is None:
            problems.append(f"{where}: unknown setting '{key}'")
            continue
        kind = d.get("type")
        if kind in ("select", "radio"):
            options = {o.get("value") for o in d.get("options", [])}
            if value not in options:
                problems.append(f"{where}: '{key}' = {value!r} is not one of {sorted(options)}")
        elif kind == "range" and isinstance(value, (int, float)):
            low, high = d.get("min"), d.get("max")
            if (low is not None and value < low) or (high is not None and value > high):
                problems.append(f"{where}: '{key}' = {value} is outside {low}–{high}")
        elif kind == "color_scheme" and schemes and value and value not in schemes:  # "" means the default
            problems.append(f"{where}: colour scheme {value!r} doesn't exist")


def check_template(theme, path, schemes):
    problems = []
    template = load_json(path)
    sections = template.get("sections", {})
    if len(sections) > 25:
        problems.append(f"{path}: {len(sections)} sections (Shopify allows 25 per template)")
    for key in template.get("order", []):
        if key not in sections:
            problems.append(f"{path}: 'order' lists '{key}' but there's no such section")
    for key, section in sections.items():
        where = f"{path} › {key} ({section.get('type')})"
        schema = section_schema(theme, section.get("type", ""))
        if schema is None:
            problems.append(f"{where}: no sections/{section.get('type')}.liquid in the theme")
            continue
        check_settings(where, section.get("settings"), schema.get("settings", []), schemes, problems)
        block_defs = {b.get("type"): b for b in schema.get("blocks", [])}
        for block_key, block in (section.get("blocks") or {}).items():
            block_type = block.get("type")
            if str(block_type).startswith("shopify://apps/"):
                continue  # an app block: its settings belong to the app
            if block_type == "@app" or block_type in block_defs:
                if block_type in block_defs:
                    check_settings(f"{where} › block {block_key}", block.get("settings"),
                                   block_defs[block_type].get("settings", []), schemes, problems)
            elif "@theme" not in block_defs:
                problems.append(f"{where}: block type '{block_type}' isn't defined in the section")
        for block_key in section.get("block_order", []):
            if block_key not in (section.get("blocks") or {}):
                problems.append(f"{where}: 'block_order' lists '{block_key}' but there's no such block")
    return problems


def main(paths):
    if not paths:
        print(__doc__)
        return 2
    theme = Path.cwd()
    schemes = colour_schemes(theme)
    problems = []
    for path in paths:
        problems += check_template(theme, path, schemes)
    for p in problems:
        print("✗", p)
    if not problems:
        print(f"✓ {len(paths)} template(s) match their section schemas")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
