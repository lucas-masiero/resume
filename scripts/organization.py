"""Read the Cohesian sources registered in the organization workspace."""
import json
from pathlib import Path
import re
import subprocess
import tomllib

WORKSPACE = "cohesian/ws-organization"


def git(root, *args):
    result = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)
    if result.returncode:
        raise ValueError(f"{root.name}: {result.stderr.strip() or 'git command failed'}")
    return result.stdout


def revision(root, repository):
    if not root.is_dir() or Path(git(root, "rev-parse", "--show-toplevel").strip()) != root:
        raise ValueError(f"Expected a checkout of {repository} at {root}")
    origin = git(root, "remote", "get-url", "origin").strip()
    match = re.fullmatch(r"(?:git@github\.com:|ssh://git@github\.com/|https://github\.com/)(.+)", origin)
    if not match or match[1].removesuffix(".git").lower() != repository.lower():
        raise ValueError(f"Origin does not match {repository} at {root}")
    return git(root, "rev-parse", "HEAD").strip()


def fetch(workspace):
    workspace = workspace.resolve()
    head = revision(workspace, WORKSPACE)
    manifest_path = ".workit.toml"
    manifest = tomllib.loads(git(workspace, "show", f"{head}:{manifest_path}"))
    if manifest.get("version") != 1:
        raise ValueError("Unsupported ws-organization Workit manifest version")
    checkouts = {}
    for node in manifest["nodes"]:
        if node["kind"] == "w":
            repository = node["repository"]
            if repository in checkouts:
                raise ValueError(f"Duplicate repository in ws-organization: {repository}")
            checkouts[repository] = node["path"]
    sources = {"workspace": {"repository": WORKSPACE, "revision": head, "path": manifest_path}}
    revisions = {}

    def read(key, repository, path):
        if repository not in checkouts:
            raise ValueError(f"Repository is absent from ws-organization: {repository}")
        checkout = (workspace / checkouts[repository]).resolve()
        if not checkout.is_relative_to(workspace) or checkout == workspace:
            raise ValueError(f"Checkout is outside ws-organization: {repository}")
        if repository not in revisions:
            revisions[repository] = revision(checkout, repository)
        sha = revisions[repository]
        sources[key] = {"repository": repository, "revision": sha, "path": path}
        return git(checkout, "show", f"{sha}:{path}")

    arch = json.loads(read("architecture", "cohesian/arch", "architecture.json"))
    if arch.get("schemaVersion") != 2:
        raise ValueError("Unsupported Cohesian architecture schema version")
    repositories = arch["repositories"]
    core = repositories["core"]
    gateway = json.loads(read("gateway", repositories["gateway"], "site.json"))
    identity = read("identity", core, "introduction.md")
    principles = json.loads(read("principles", core, "principles.json"))
    funds = read("funds", repositories.get("fundsArch", "cohesian-funds/arch"), "README.md")

    identity = " ".join(identity.split())
    founding = re.search(r"founded by (.+?) in ([A-Z][a-z]+ \d{4})\.", identity)
    purpose = re.search(r"Cohesian complements [^.]+\.", identity)
    if not founding or not purpose:
        raise ValueError("Cohesian Core introduction has an unrecognized founding or purpose statement")
    _, _, funds_body = funds.strip().partition("\n\n")
    funds_summary = " ".join(funds_body.split("\n\n", 1)[0].split())
    if not funds_summary:
        raise ValueError("Cohesian Funds README is missing its introduction")
    generator = repositories.get("fundsBookGenerator", "cohesian-funds/generator-bk")
    if generator not in checkouts:
        raise ValueError(f"Repository is absent from ws-organization: {generator}")

    how = {}
    for domain, consumer in (("gateway", "gateway"), ("tools", "toolsSite"), ("essays", "essaysSite")):
        inputs = [edge for edge in arch["dependencies"] if edge["consumer"] == consumer]
        if len(inputs) != 1:
            raise ValueError(f"Expected one content source for {consumer} in Cohesian architecture")
        edge = inputs[0]
        source_repository = repositories[edge["source"]]
        for repository in (repositories[consumer], source_repository):
            if repository not in checkouts:
                raise ValueError(f"Repository is absent from ws-organization: {repository}")
        how[domain] = {
            "url": arch["domains"][domain],
            "repository": repositories[consumer],
            "sourceRepository": source_repository,
            "contract": edge["contract"],
        }
    for domain, fields in (
        ("tools", ("dailyUse", "maintained", "usageTransitions")),
        ("essays", ("kinds", "currentFocus", "introductoryBooks", "completeMonograph")),
    ):
        details = arch.get(domain, {})
        how[domain].update({field: details[field] for field in fields if field in details})

    publication = arch["publicationPipeline"]
    how["publication"] = {
        "authoring": publication["source"],
        "pipeline": [publication["merge"], *publication["convert"]],
        "publicScope": publication["publicScope"],
    }
    if "glyph" in publication:
        how["publication"]["glyph"] = publication["glyph"]
    how["funds"] = {
        "architectureRepository": sources["funds"]["repository"],
        "generatorRepository": generator,
        "language": "es",
        "summary": funds_summary,
    }
    if "funds" in arch:
        funds_details = arch["funds"]
        initial_product = funds_details["initialProduct"]
        how["funds"]["purpose"] = funds_details["purpose"]
        how["funds"]["initialProduct"] = {
            field: initial_product[field] for field in ("kind", "status", "referencePipeline")
        }
    return {
        "$schema": "../../schemas/organization.schema.json",
        "schemaVersion": 1,
        "id": "cohesian",
        "name": gateway["name"],
        "url": gateway["url"],
        "tagline": principles["identity"][0],
        "coreUrl": gateway["links"]["core"],
        "founded": {"by": founding[1], "when": founding[2]},
        "what": gateway["description"],
        "why": {"purpose": purpose[0], "principles": principles["principles"]},
        "how": how,
        "sources": sources,
    }
