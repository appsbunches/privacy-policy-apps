#!/usr/bin/env python3
"""Build <slug>/index.html for every app in apps.json, and the README table."""
import json
import re
from datetime import date
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE_URL = "https://appsbunches.github.io/privacy-policy-apps"
KEYS = {"slug", "name", "country", "updated", "email", "phone", "website"}
RESERVED = {"template"}
MONTHS = ("January February March April May June July August September "
          "October November December").split()


def check(app):
    label = app.get("slug") or app.get("name") or "?"

    def need(ok, message):
        if not ok:
            raise SystemExit(f"apps.json: {label}: {message}")

    need(not set(app) - KEYS, f"unknown keys {sorted(set(app) - KEYS)}")
    slug = app.get("slug", "")
    need(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug) and slug not in RESERVED,
         "slug must be lowercase English letters, digits and hyphens")
    need(app.get("name", "").strip(), "name is missing")
    need(re.fullmatch(r"\d{4}-\d{2}-\d{2}", app.get("updated", "")),
         "updated must be YYYY-MM-DD")
    need(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", app.get("email", "")),
         "email is missing or invalid")
    if app.get("phone"):
        need(re.fullmatch(r"\+\d{8,15}", app["phone"]),
             "phone must look like +9665XXXXXXXX")
    if app.get("website"):
        need(re.fullmatch(r"https?://\S+", app["website"]),
             "website must start with https://")


def render(template, app):
    day = date.fromisoformat(app["updated"])
    email = escape(app["email"])
    contact = [f'<li>By email: <a href="mailto:{email}">{email}</a></li>']
    if app.get("phone"):
        phone = escape(app["phone"])
        contact.append(f'<li>By phone number: <a href="tel:{phone}" dir="ltr">{phone}</a></li>')
    if app.get("website"):
        site = escape(app["website"])
        contact.append(f'<li>By visiting our website: <a href="{site}" target="_blank" '
                       f'rel="noopener">{site}</a></li>')
    values = {
        "APP_NAME": escape(app["name"].strip()),
        "DATE_ISO": app["updated"],
        "DATE_TEXT": f"{MONTHS[day.month - 1]} {day.day:02d}, {day.year}",
        "COUNTRY": escape(app.get("country") or "Saudi Arabia"),
        "CONTACT_ITEMS": "\n".join(contact),
    }
    return re.sub(r"\{\{(\w+)\}\}", lambda m: values[m[1]], template)


def main():
    apps = json.loads((ROOT / "apps.json").read_text(encoding="utf-8"))
    for app in apps:
        check(app)
    if len({a["slug"] for a in apps}) != len(apps):
        raise SystemExit("apps.json: two apps share one slug")

    template = (ROOT / "template/privacy-policy.html").read_text(encoding="utf-8")
    rows = ["| App | Privacy policy |", "|---|---|"]
    for app in apps:
        page = ROOT / app["slug"] / "index.html"
        page.parent.mkdir(exist_ok=True)
        page.write_text(render(template, app), encoding="utf-8")
        url = f"{BASE_URL}/{app['slug']}/"
        name = app["name"].strip().replace("|", "\\|")
        rows.append(f"| {name} | {url} |")
        print(url)

    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    start, end = "<!-- apps:start -->", "<!-- apps:end -->"
    head, rest = text.split(start)
    tail = rest.split(end)[1]
    readme.write_text(head + start + "\n" + "\n".join(rows) + "\n" + end + tail, encoding="utf-8")


if __name__ == "__main__":
    main()
