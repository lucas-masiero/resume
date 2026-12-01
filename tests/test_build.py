import importlib.util
import json
from pathlib import Path
import shutil
import sys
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
        shutil.copyfile(ROOT / "cfg.toml", root / "cfg.toml")
        for name in ["assets", "schemas", "data/core"]:
            shutil.copytree(ROOT / name, root / name)
        config = builder.read_json(ROOT / "build.config.json")
        config["resumyPath"] = str((ROOT / config["resumyPath"]).resolve())
        (root / "build.config.json").write_text(json.dumps(config))
        return root

    def test_compiles_native_cv_with_saved_inputs(self):
        root = self.fixture()
        profile = builder.read_profile(root)
        self.assertEqual([item["id"] for item in profile["projects"]], ["home-solutions"])
        self.assertEqual([item["id"] for item in profile["education"]["practice"]], ["leetcode"])
        data, source = builder.dependencies(root)
        self.assertTrue(source.is_dir())
        self.assertEqual(data["schema_version"], 1)
        self.assertEqual(data["person"]["name"], "Lucas Masiero")
        self.assertTrue((root / builder.CV_PATH.parent / data["person"]["profile_pic"]).is_file())
        self.assertFalse((root / builder.CV_PATH).exists())
        sidebar = [item["title"] for item in data["sections"] if item["placement"] == "sidebar"]
        self.assertEqual(sidebar, ["Profile", "Technical Skills", "LeetCode Practice", "Interests"])
        main = {item["title"]: item["entries"] for item in data["sections"] if item["placement"] == "main"}
        self.assertEqual(list(main), ["Professional Experience", "Projects", "Organization", "Education"])
        self.assertEqual(len(main["Professional Experience"][0]["bullets"]), 6)
        self.assertEqual(len(main["Projects"]), 1)
        self.assertEqual(main["Organization"][0]["subtitle"], profile["organization"]["role"])
        organization = builder.read_json(root / builder.ORGANIZATION_PATH)
        summary = " ".join(main["Organization"][0]["paragraphs"])
        for tool in organization["how"]["tools"]["dailyUse"]:
            self.assertIn(f"https://github.com/{tool['repository']}", summary)
        self.assertIn("Essays focuses on papers.", summary)
        self.assertIn("Funds pilots puzzle books.", summary)
        self.assertIn("Tools Front and Essays Front feed their own sites.", summary)
        self.assertEqual(main["Education"][-1]["title"], "Independent Study")
        self.assertIn("Concurrency in Go", main["Education"][-1]["bullets"][1])

    def test_current_pdf_and_matching_json_are_reused_by_build(self):
        root = self.fixture()
        shutil.copytree(ROOT / "output", root / "output")
        shutil.copyfile(ROOT / builder.CV_PATH, root / builder.CV_PATH)
        pdf = root / "output/pdf/lucas-masiero-resume.pdf"
        before = pdf.read_bytes()
        data, _ = builder.dependencies(root)
        self.assertTrue(builder.output_is_current(root, data))
        with patch.object(builder, "ROOT", root), patch.object(sys, "argv", ["resume.py", "build"]), patch.object(builder, "render_pdf") as render:
            builder.main()
            render.assert_not_called()
        self.assertEqual(pdf.read_bytes(), before)
        profile_path = root / builder.PROFILE_PATH
        profile = builder.read_json(profile_path)
        profile["personalData"]["headline"] = "Changed headline"
        profile_path.write_bytes(builder.json_bytes(profile))
        changed, _ = builder.dependencies(root)
        self.assertFalse(builder.output_is_current(root, changed))

    @staticmethod
    def stage_pdf(command, **kwargs):
        Path(command[command.index("--output") + 1]).write_bytes(b"%PDF-test fixture")

    def test_render_saves_exact_input_and_fingerprints(self):
        root = self.fixture()
        data, source = builder.dependencies(root)
        with patch.object(builder.subprocess, "run", side_effect=self.stage_pdf):
            builder.render_pdf(root, data, source)
        self.assertEqual((root / builder.CV_PATH).read_bytes(), builder.json_bytes(data))
        self.assertEqual((root / "output/pdf/lucas-masiero-resume.json").read_bytes(), builder.json_bytes(data))
        self.assertEqual(builder.read_json(root / "output/pdf/resume-source.json"), builder.pdf_fingerprint(root, data))

    def test_input_changes_during_render_are_rejected_before_replacing_output(self):
        root = self.fixture()
        data, source = builder.dependencies(root)

        def change(command, **kwargs):
            self.stage_pdf(command)
            (root / "cfg.toml").write_text("changed")

        with patch.object(builder.subprocess, "run", side_effect=change), self.assertRaisesRegex(ValueError, "changed during"):
            builder.render_pdf(root, data, source)
        self.assertFalse((root / "output/pdf/lucas-masiero-resume.pdf").exists())

    def test_duplicate_keys_and_unsafe_files_are_rejected(self):
        root = self.fixture()
        (root / "duplicate.json").write_text('{"x":1,"x":2}')
        with self.assertRaisesRegex(ValueError, "duplicate"):
            builder.read_json(root / "duplicate.json")
        with self.assertRaisesRegex(ValueError, "Unsafe"):
            builder.local_file(root, "../secret.png")
        (root / "photo.png").symlink_to(ROOT / "assets/profile.png")
        with self.assertRaisesRegex(ValueError, "Symlinks"):
            builder.local_file(root, "photo.png")


if __name__ == "__main__":
    unittest.main()
