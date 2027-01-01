#!/usr/bin/env python3
"""Check every episodes/*.yaml: required fields, a source URL, id matching the file name."""
import glob, os, sys
import yaml
REQUIRED = ["id", "title", "date_of_event", "source", "verified", "what_happened"]
errors = []
for path in sorted(glob.glob("episodes/*.yaml")):
    name = os.path.basename(path)
    if name == "TEMPLATE.yaml":
        continue
    try:
        data = yaml.safe_load(open(path, encoding="utf-8"))
    except yaml.YAMLError as e:
        errors.append(f"{name}: invalid YAML ({e})"); continue
    if not isinstance(data, dict):
        errors.append(f"{name}: not a mapping"); continue
    for f in REQUIRED:
        if data.get(f) in (None, ""):
            errors.append(f"{name}: missing '{f}'")
    if not str(data.get("source", "")).startswith(("http://", "https://")):
        errors.append(f"{name}: 'source' must be a URL")
    if str(data.get("id")) != name[:-5]:
        errors.append(f"{name}: id '{data.get('id')}' does not match file name")
    if data.get("verified") is True and not data.get("verified_by"):
        errors.append(f"{name}: verified is true but 'verified_by' is empty")
    for r in data.get("remedies") or []:
        if r.get("tested") is True and not r.get("how_to_test"):
            errors.append(f"{name}: a remedy marked tested has no method")
print("\n".join(errors) if errors else "All episodes valid.")
sys.exit(1 if errors else 0)
