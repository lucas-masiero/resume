import importlib.util
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("resume_builder", ROOT / "scripts/resume.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


class ResumeBuildTests(unittest.TestCase):
    def fixture(self):
        temporary = tempfile.TemporaryDirectory(prefix="resume-build-test-")
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        for name in ["assets", "schemas", "data/profile", "data/organizations"]:
            shutil.copytree(ROOT / name, root / name)
        shutil.copyfile(ROOT / "cfg.toml", root / "cfg.toml")
        return root

    def test_native_input_matches_sources(self):
        data = builder.dependencies(ROOT)
        builder.check_input(ROOT, data)
        self.assertEqual(data["schema_version"], 1)
        self.assertTrue((ROOT / builder.CV_PATH.parent / data["person"]["profile_pic"]).is_file())
        self.assertEqual([s["title"] for s in data["sections"] if s["placement"] == "main"],
                         ["Professional Experience", "Organizations", "Education"])
        profile = builder.read_profile(ROOT)
        self.assertNotIn("projects", profile)
        self.assertNotIn("organization", profile)
        orgs = builder.read_organizations(ROOT)
        self.assertEqual([o["id"] for o in orgs], ["microships", "cohesian"])
        section = next(s for s in data["sections"] if s["title"] == "Organizations")
        self.assertEqual(section["entries"], [builder.organization_entry(o) for o in orgs])
        experience = next(s for s in data["sections"] if s["title"] == "Professional Experience")
        self.assertEqual(len(experience["entries"]), len(profile["job"]["professionalExperience"]))

    def test_optional_organization_start_date(self):
        root = self.fixture()
        path = root / "data/organizations/microships/instance.json"
        org = builder.read_json(path)
        org.pop("startDate", None)
        self.assertNotIn("period", builder.organization_entry(org))
        org["startDate"] = "2026-12-01"
        self.assertEqual(builder.organization_entry(org)["period"], "Dec 2026 - Present")
        org["startDate"] = "2026-02-30"
        path.write_bytes(builder.json_bytes(org))
        with self.assertRaisesRegex(ValueError, "startDate"):
            builder.dependencies(root)

    def test_build_is_idempotent_and_does_not_render(self):
        root = self.fixture()
        data = builder.dependencies(root)
        with self.assertRaisesRegex(ValueError, "missing or stale"):
            builder.check_input(root, data)
        self.assertTrue(builder.write_input(root, data))
        self.assertFalse(builder.write_input(root, data))
        builder.check_input(root, data)
        self.assertFalse((root / "output").exists())
        path = root / builder.PROFILE_PATH
        profile = builder.read_json(path)
        profile["personalData"]["headline"] = "Changed headline"
        path.write_bytes(builder.json_bytes(profile))
        changed = builder.dependencies(root)
        with self.assertRaisesRegex(ValueError, "missing or stale"):
            builder.check_input(root, changed)
        self.assertTrue(builder.write_input(root, changed))
        builder.check_input(root, changed)

    def test_rejects_mismatched_organization_identity_and_document(self):
        root = self.fixture()
        path = root / "data/organizations/cohesian/instance.json"
        original = path.read_bytes()
        organization = builder.read_json(path)
        organization["id"] = "microships"
        path.write_bytes(builder.json_bytes(organization))
        with self.assertRaisesRegex(ValueError, "ID does not match"):
            builder.dependencies(root)
        path.write_bytes(original)
        (path.parent / "instance.md").write_text("# Wrong document\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "document title mismatch"):
            builder.dependencies(root)

    def test_render_verified_pdf_and_preserve_on_failure(self):
        from reportlab.pdfgen.canvas import Canvas
        root = self.fixture()
        data = builder.dependencies(root)
        builder.write_input(root, data)
        checkout = root / "resumy-checkout"
        package = checkout / "src/resumy"
        package.mkdir(parents=True)
        for name in ("__main__.py", "schema.py"):
            (package / name).touch()

        def render(command, **kwargs):
            target = Path(command[command.index("--output") + 1])
            pdf = Canvas(str(target))
            pdf.drawString(40, 750, "Professional Experience")
            pdf.drawString(40, 730, "Microships Cohesian Education")
            pdf.save()

        with patch.object(builder.subprocess, "run", side_effect=render):
            self.assertEqual(builder.render_pdf(root, data, checkout), 1)
        output = root / "output/resume.pdf"
        previous = output.read_bytes()
        self.assertEqual(output.with_suffix(".json").read_bytes(), (root / builder.CV_PATH).read_bytes())
        stamp = builder.read_json(root / "output/resume-source.json")
        for name, digest in stamp.items():
            self.assertEqual(builder.hashlib.sha256((root / name).read_bytes()).hexdigest(), digest)
        with patch.object(builder.subprocess, "run", side_effect=OSError("render failed")):
            with self.assertRaises(OSError):
                builder.render_pdf(root, data, checkout)
        self.assertEqual(output.read_bytes(), previous)

    def test_rejects_projects_and_duplicate_keys(self):
        root = self.fixture()
        path = root / builder.PROFILE_PATH
        profile = builder.read_json(path)
        profile["projects"] = []
        path.write_bytes(builder.json_bytes(profile))
        with self.assertRaises(ValueError):
            builder.dependencies(root)
        (root / "duplicate.json").write_text('{"x":1,"x":2}')
        with self.assertRaisesRegex(ValueError, "duplicate"):
            builder.read_json(root / "duplicate.json")
        with self.assertRaisesRegex(ValueError, "Unsafe"):
            builder.local_file(root, "../secret.png")


if __name__ == "__main__":
    unittest.main()
