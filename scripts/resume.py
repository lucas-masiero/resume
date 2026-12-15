#!/usr/bin/env python3
"""Validate sources, compile native Resumy input, and render the CV."""
import argparse
import hashlib
import os
import subprocess
import json
from datetime import date
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
PROFILE_PATH = Path("data/profile/instance.json")
ORGANIZATIONS_PATH = Path("data/organizations")
CV_PATH = Path("input/resume.json")
ORGANIZATION_IDS = ("microships", "cohesian")

sys.dont_write_bytecode = True


def read_json(file):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"{file}: duplicate key {key}")
            result[key] = value
        return result
    return json.loads(Path(file).read_text(encoding="utf-8"), object_pairs_hook=unique)


def json_bytes(data):
    return (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def validate(data, schema_path, label):
    schema = read_json(schema_path)
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
    error = next(validator.iter_errors(data), None)
    if error:
        raise ValueError(f"{label} {error.json_path}: {error.message}")


def local_file(base, relative):
    if not isinstance(relative, str) or not re.fullmatch(r"[\w.-]+(?:/[\w.-]+)*", relative) or any(part in {".", ".."} for part in relative.split("/")):
        raise ValueError(f"Unsafe local file: {relative}")
    candidate = base
    for part in relative.split("/"):
        candidate /= part
        if candidate.is_symlink():
            raise ValueError(f"Symlinks are unsupported: {relative}")
    if not candidate.is_file():
        raise ValueError(f"Missing local file: {relative}")
    return candidate


def read_profile(root):
    profile = read_json(root / PROFILE_PATH)
    validate(profile, root / PROFILE_PATH.parent / "schema.json", str(PROFILE_PATH))
    ids = [item["id"] for item in profile["education"]["practice"]]
    if len(ids) != len(set(ids)):
        raise ValueError("Profile practice IDs must be unique")
    portrait = profile["personalData"].get("portrait")
    if portrait:
        local_file(root, portrait)
    return profile


def practice_entry(project):
    return {
        "title": f"[{project['name']}]({project['repositoryUrl']})",
        "subtitle": project["role"],
        "bullets": [project["description"], *project.get("details", [])],
    }


def read_organizations(root):
    directory = root / ORGANIZATIONS_PATH
    actual = {item.name for item in directory.iterdir() if item.is_dir()}
    if actual != set(ORGANIZATION_IDS):
        raise ValueError("Unexpected organization directories: " + ", ".join(sorted(actual)))
    organizations = []
    for identity in ORGANIZATION_IDS:
        folder = directory / identity
        if folder.is_symlink():
            raise ValueError(f"Symlink organization directory: {identity}")
        instance_path = local_file(root, f"{ORGANIZATIONS_PATH}/{identity}/instance.json")
        organization = read_json(instance_path)
        validate(organization, directory / "schema.json", str(instance_path))
        if organization["id"] != identity:
            raise ValueError(f"Organization ID does not match directory: {identity}")
        document = local_file(root, f"{ORGANIZATIONS_PATH}/{identity}/{organization['document']}")
        markdown = document.read_text(encoding="utf-8")
        if not markdown.startswith(f"# {organization['name']} — {organization['tagline']}\n"):
            raise ValueError(f"Organization document title mismatch: {identity}")
        for highlight in organization["highlights"]:
            if highlight["markdown"] not in markdown:
                raise ValueError(f"Organization highlight differs from Markdown: {identity}")
        organizations.append(organization)
    return organizations


def organization_entry(organization):
    entry = {
        "title": f"[{organization['name']}]({organization['links'][0]['href']}) — {organization['tagline']}",
        "subtitle": organization["role"],
        "paragraphs": [organization["resume"]["summary"]],
        "bullets": organization["resume"]["bullets"],
    }
    if "startDate" in organization:
        start = date.fromisoformat(organization["startDate"])
        entry["period"] = f"{start:%b %Y} - Present"
    return entry


def compile_cv(profile, organizations):
    personal = profile["personalData"]
    person = {key: personal[key] for key in ("name", "headline", "email", "phone") if key in personal}
    if personal.get("portrait"):
        person["profile_pic"] = f"../{personal['portrait']}"
    links = [personal["website"]] if "website" in personal else []
    for key, label in (("linkedin", "LinkedIn"), ("github", "GitHub")):
        if key in personal["links"]:
            links.append({"label": label, "url": personal["links"][key]})
    if links:
        person["links"] = links

    experience = []
    for item in profile["job"]["professionalExperience"]:
        entry = {"title": f"{item['role']} - {item['organization']}", "period": item["period"], "bullets": item["details"]}
        if "context" in item:
            entry["subtitle"] = item["context"]
        if "location" in item:
            entry["location"] = item["location"]
        experience.append(entry)

    learning = profile["education"]
    education = []
    for item in learning["university"]:
        entry = {key: item[key] for key in ("title", "period") if key in item}
        if "summary" in item:
            entry["paragraphs"] = [item["summary"]]
        if "details" in item:
            entry["bullets"] = item["details"]
        education.append(entry)

    study = learning["independentStudy"]
    study_notes = []
    for book in study["books"]:
        title = " and ".join(f"_{title}_" for title in book["titles"])
        if "author" in book:
            title += f" by {book['author']}"
        study_notes.append(f"{title} — {book['notes']}")
    if "topics" in study:
        study_notes.append(f"Studied {', '.join(study['topics'])}.")
    education.append({"title": "Independent Study", "period": study["period"], "bullets": study_notes})

    languages = ", ".join(
        f"Native {item['name']}" if item["proficiency"].lower() == "native"
        else f"{item['name']} ({item['proficiency']})"
        for item in personal["languages"]
    )
    sections = [
        {"title": "Profile", "placement": "sidebar", "paragraphs": [personal["location"], personal["summary"], languages]},
        {"title": "Technical Skills", "placement": "sidebar", "entries": [
            {"title": group, "paragraphs": [", ".join(skills)]}
            for group, skills in learning["technicalSkills"].items()
        ]},
    ]
    if learning["practice"]:
        sections.append({"title": "LeetCode Practice", "placement": "sidebar",
                         "entries": [practice_entry(item) for item in learning["practice"]]})
    if "interests" in personal:
        sections.append({"title": "Interests", "placement": "sidebar", "paragraphs": [personal["interests"]]})
    sections.extend([
        {"title": "Professional Experience", "placement": "main", "entries": experience},
        {"title": "Organizations", "placement": "main", "entries": [organization_entry(item) for item in organizations]},
        {"title": "Education", "placement": "main", "entries": education},
    ])
    return {"schema_version": 1, "person": person, "sections": sections}


def dependencies(root):
    data = compile_cv(read_profile(root), read_organizations(root))
    validate(data, root / "schemas/resumy-cv-v1.schema.json", "Resumy CV")
    return data


def check_input(root, data):
    path = root / CV_PATH
    if not path.is_file() or path.read_bytes() != json_bytes(data):
        raise ValueError(f"{CV_PATH} is missing or stale; run build")


def write_input(root, data):
    target = root / CV_PATH
    content = json_bytes(data)
    if target.is_file() and target.read_bytes() == content:
        return False
    target.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".resume-", dir=target.parent) as directory:
        staged = Path(directory) / target.name
        staged.write_bytes(content)
        staged.replace(target)
    return True



def resumy_source(root, checkout=None):
    if checkout is None:
        config = read_json(root / "build.config.json")
        if set(config) != {"schemaVersion", "resumyPath"} or config["schemaVersion"] != 1:
            raise ValueError("Unsupported build.config.json contract")
        checkout = root / config["resumyPath"]
    source = (Path(checkout).expanduser().resolve() / "src")
    if not all((source / "resumy" / name).is_file() for name in ("__main__.py", "schema.py")):
        raise ValueError("Resumy checkout missing; pass --resumy-path /path/to/resumy")
    return source


def render_snapshot(root, data):
    paths = [root / CV_PATH, root / "cfg.toml", root / PROFILE_PATH]
    paths.extend(root / ORGANIZATIONS_PATH / identity / "instance.json" for identity in ORGANIZATION_IDS)
    portrait = data["person"].get("profile_pic")
    if portrait:
        paths.append(local_file(root, portrait.removeprefix("../")))
    return {path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in paths}


def verify_pdf(path):
    from pypdf import PdfReader
    reader = PdfReader(path)
    if not reader.pages or reader.is_encrypted:
        raise ValueError("Expected a non-encrypted PDF with at least one page")
    content = " ".join(" ".join((page.extract_text() or "").split()) for page in reader.pages)
    folded = content.casefold()
    for label in ("Microships", "Cohesian", "Professional Experience", "Education"):
        if label.casefold() not in folded:
            raise ValueError(f"Rendered PDF is missing expected text: {label}")
    return len(reader.pages)


def render_pdf(root, data, checkout=None, executable=None):
    check_input(root, data)
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    if executable:
        command, cwd = [executable], root
    else:
        cwd = resumy_source(root, checkout)
        env["PYTHONPATH"] = str(cwd)
        command = [sys.executable, "-m", "resumy"]
    before = render_snapshot(root, data)
    # Stable ReportLab metadata across local rebuilds of unchanged sources.
    latest = max((root / name).stat().st_mtime for name in before)
    env.setdefault("SOURCE_DATE_EPOCH", str(int(latest)))
    output = root / "output"
    output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".resume-", dir=output) as directory:
        staged = Path(directory) / "resume.pdf"
        subprocess.run([*command, "cv",
                        "--config", str(root / "cfg.toml"),
                        "--data", str(root / CV_PATH),
                        "--output", str(staged), "--force"],
                       cwd=cwd, env=env, check=True)
        pages = verify_pdf(staged)
        if dependencies(root) != data or render_snapshot(root, data) != before:
            raise ValueError("Resume inputs changed during rendering; retry")
        # The manifest is the commit marker. Consumers reject a partial or mixed set.
        before["output/resume.pdf"] = hashlib.sha256(staged.read_bytes()).hexdigest()
        staged.with_suffix(".json").write_bytes(json_bytes(data))
        (staged.parent / "resume-source.json").write_bytes(json_bytes(before))
        for filename in ("resume.json", "resume.pdf", "resume-source.json"):
            (staged.parent / filename).replace(output / filename)
    return pages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="validate sources, native CV and committed input")
    commands.add_parser("build", help="compile input/resume.json without rendering a PDF")
    pdf = commands.add_parser("pdf", help="render output/resume.pdf from current native input")
    engine = pdf.add_mutually_exclusive_group()
    engine.add_argument("--resumy-path", type=Path, help="local checkout of lucas-masiero/resumy")
    engine.add_argument("--resumy", help="use an installed Resumy executable")
    args = parser.parse_args()
    data = dependencies(ROOT)
    if args.command == "check":
        check_input(ROOT, data)
        print("Sources and input/resume.json are valid and current.")
    elif args.command == "pdf":
        pages = render_pdf(ROOT, data, args.resumy_path, args.resumy)
        print(f"Generated output/resume.pdf ({pages} pages).")
    else:
        changed = write_input(ROOT, data)
        print("Generated input/resume.json." if changed else "input/resume.json is current.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as error:
        print(f"Resume: {error}", file=sys.stderr)
        raise SystemExit(1)
