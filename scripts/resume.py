#!/usr/bin/env python3
"""Validate Profile, refresh Cohesian data, and build the native Resumy CV."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
PROFILE_PATH = Path("data/core/profile.json")
ORGANIZATION_PATH = Path("data/core/organization.json")
CV_PATH = Path("data/resume.json")
OUTPUT_PATH = Path("output/pdf")
CV_NAME = "lucas-masiero-resume"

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


def resumy_source(root):
    config = read_json(root / "build.config.json")
    if set(config) != {"schemaVersion", "resumyPath"} or config["schemaVersion"] != 1:
        raise ValueError("Unsupported build.config.json contract")
    source = (root / config["resumyPath"] / "src").resolve()
    if not (source / "resumy/schema.py").is_file():
        raise ValueError("Resumy source missing; set resumyPath in build.config.json")
    return source


def read_profile(root):
    profile = read_json(root / PROFILE_PATH)
    validate(profile, root / "schemas/profile.schema.json", str(PROFILE_PATH))
    ids = [item["id"] for item in profile["projects"] + profile["education"]["practice"]]
    if len(ids) != len(set(ids)):
        raise ValueError("Profile project and practice IDs must be unique")
    portrait = profile["personalData"].get("portrait")
    if portrait:
        local_file(root, portrait)
    return profile


def project_entry(project):
    return {
        "title": f"[{project['name']}]({project['repositoryUrl']})",
        "subtitle": project["role"],
        "bullets": [project["description"], *project.get("details", [])],
    }


def compile_cv(profile, organization):
    affiliation = profile["organization"]
    if affiliation["id"] != organization["id"]:
        raise ValueError("Profile organization ID does not match its organization data")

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

    organization_entry = {
        "title": f"[{organization['name']}]({organization['url']})",
        "paragraphs": [organization["what"], organization["why"]["purpose"]],
    }
    how = organization["how"]
    activity = []
    tool_links = []
    for tool in how["tools"].get("dailyUse", []):
        repository = tool["repository"]
        name = repository.rsplit("/", 1)[1].title()
        tool_links.append(f"[{name}](https://github.com/{repository})")
    if tool_links:
        names = " and ".join(filter(None, (", ".join(tool_links[:-1]), tool_links[-1])))
        activity.append(f"Develops {names}.")
    if focus := how["essays"].get("currentFocus"):
        activity.append(f"Essays focuses on {focus}s.")
    product = how["funds"].get("initialProduct")
    if product and product["status"] == "pilot":
        activity.append(f"Funds pilots {product['kind']}.")
    contribution = affiliation.get("contribution")
    if contribution:
        topology = "Core feeds Gateway. Tools Front and Essays Front feed their own sites."
        organization_entry["paragraphs"] = [" ".join([
            organization["what"], *contribution["paragraphs"], topology, *activity,
        ])]
    elif activity:
        organization_entry["paragraphs"] = [" ".join(organization_entry["paragraphs"] + activity)]
    if organization["founded"]["by"] == person["name"]:
        organization_entry["subtitle"] = affiliation.get("role", "Founder")
        organization_entry["period"] = f"{organization['founded']['when']} - Present"

    languages = ", ".join(f"{item['name']} ({item['proficiency']})" for item in personal["languages"])
    sections = [
        {"title": "Profile", "placement": "sidebar", "paragraphs": [personal["location"], personal["summary"], languages]},
        {"title": "Technical Skills", "placement": "sidebar", "entries": [
            {"title": group, "paragraphs": [", ".join(skills)]}
            for group, skills in learning["technicalSkills"].items()
        ]},
    ]
    if learning["practice"]:
        sections.append({"title": "LeetCode Practice", "placement": "sidebar",
                         "entries": [project_entry(item) for item in learning["practice"]]})
    if "interests" in personal:
        sections.append({"title": "Interests", "placement": "sidebar", "paragraphs": [personal["interests"]]})
    sections.extend([
        {"title": "Professional Experience", "placement": "main", "entries": experience},
        {"title": "Projects", "placement": "main", "entries": [project_entry(item) for item in profile["projects"]]},
        {"title": "Organization", "placement": "main", "entries": [organization_entry]},
        {"title": "Education", "placement": "main", "entries": education},
    ])
    return {"schema_version": 1, "person": person, "sections": sections}


def dependencies(root):
    profile = read_profile(root)
    organization = read_json(root / ORGANIZATION_PATH)
    validate(organization, root / "schemas/organization.schema.json", str(ORGANIZATION_PATH))
    data = compile_cv(profile, organization)
    validate(data, root / "schemas/resumy-cv-v1.schema.json", "Resumy CV")
    return data, resumy_source(root)


def pdf_fingerprint(root, data):
    files = {
        "resume": json_bytes(data), "theme": (root / "cfg.toml").read_bytes(),
        "profile": (root / PROFILE_PATH).read_bytes(), "organization": (root / ORGANIZATION_PATH).read_bytes(),
    }
    if data["person"].get("profile_pic"):
        files["portrait"] = local_file(root, data["person"]["profile_pic"].removeprefix("../")).read_bytes()
    return {name: hashlib.sha256(content).hexdigest() for name, content in files.items()}


def output_is_current(root, data):
    output = root / OUTPUT_PATH
    source_json = json_bytes(data)
    try:
        with (output / f"{CV_NAME}.pdf").open("rb") as pdf:
            return (pdf.read(5) == b"%PDF-"
                    and read_json(output / "resume-source.json") == pdf_fingerprint(root, data)
                    and (output / f"{CV_NAME}.json").read_bytes() == source_json
                    and (root / CV_PATH).read_bytes() == source_json)
    except (OSError, ValueError):
        return False


def render_pdf(root, data, source):
    before = pdf_fingerprint(root, data)
    output = root / OUTPUT_PATH
    output.mkdir(parents=True, exist_ok=True)
    env = {**os.environ, "PYTHONPATH": str(source), "PYTHONDONTWRITEBYTECODE": "1"}
    portrait = data["person"].get("profile_pic")
    with TemporaryDirectory(prefix=".resume-", dir=output) as temporary:
        staged = Path(temporary)
        source_json = json_bytes(data)
        native_input = staged / CV_PATH.name
        native_input.write_bytes(source_json)
        pdf = staged / f"{CV_NAME}.pdf"
        command = [sys.executable, "-m", "resumy", "cv", "--config", str(root / "cfg.toml"),
                   "--data", str(native_input), "--output", str(pdf), "--force"]
        if portrait:
            command.extend(["--profile-pic", str(local_file(root, portrait.removeprefix("../")))])
        subprocess.run(command, cwd=root, env=env, check=True)
        with pdf.open("rb") as rendered:
            if rendered.read(5) != b"%PDF-":
                raise ValueError("Resumy did not produce a valid PDF header")
        current, current_source = dependencies(root)
        if hashlib.sha256(source_json).hexdigest() != before["resume"] or pdf_fingerprint(root, current) != before or current_source != source:
            raise ValueError("CV inputs changed during PDF rendering; run build again")
        (staged / f"{CV_NAME}.json").write_bytes(source_json)
        (staged / "resume-source.json").write_bytes(json_bytes(before))
        # Publish the fingerprint last, after the exact CV input and PDF are in place.
        pdf.replace(output / pdf.name)
        (staged / f"{CV_NAME}.json").replace(output / f"{CV_NAME}.json")
        native_input.replace(root / CV_PATH)
        (staged / "resume-source.json").replace(output / "resume-source.json")


def refresh_organization(root, workspace, check=False):
    import organization

    target = root / ORGANIZATION_PATH
    data = organization.fetch(workspace)
    validate(data, root / "schemas/organization.schema.json", str(ORGANIZATION_PATH))
    content = json_bytes(data)
    if target.is_file() and target.read_bytes() == content:
        print(f"{ORGANIZATION_PATH} is current.")
        return
    if check:
        raise ValueError(f"{ORGANIZATION_PATH} is missing or stale; run fetch-organization")
    target.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".cohesian-", dir=target.parent) as temporary:
        staged = Path(temporary) / target.name
        staged.write_bytes(content)
        staged.replace(target)
    print(f"Refreshed {ORGANIZATION_PATH} from ws-organization.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subcommands = parser.add_subparsers(dest="command", required=True)
    subcommands.add_parser("check", help="validate Profile, Cohesian and the generated CV data")
    subcommands.add_parser("build", help="build or reuse the PDF and exact native CV input")
    subcommands.add_parser("pdf", help="render a fresh PDF and exact native CV input")
    fetch = subcommands.add_parser("fetch-organization", help="read Cohesian data from the indexed Git checkouts")
    fetch.add_argument("--workspace", type=Path, default=ROOT.parents[1] / "ws-organization")
    fetch.add_argument("--check", action="store_true", help="verify the snapshot without replacing it")
    args = parser.parse_args()
    if args.command == "fetch-organization":
        refresh_organization(ROOT, args.workspace, args.check)
        return

    data, source = dependencies(ROOT)
    if args.command == "pdf" or (args.command == "build" and not output_is_current(ROOT, data)):
        render_pdf(ROOT, data, source)
    print("Profile, organization and Resumy CV are valid.")
    if args.command != "check":
        print("PDF and exact input JSON available in output/pdf/.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as error:
        print(f"Resume: {error}", file=sys.stderr)
        raise SystemExit(1)
