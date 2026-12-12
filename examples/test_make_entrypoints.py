"""Lightweight wiring checks for literal Python commands in toolkit Makefiles."""

from pathlib import Path
import re
import unittest


PYTHON_COMMAND = re.compile(
    r"(?:\$\(PYTHON\)|python3)\s+([A-Za-z0-9_./-]+\.py)(?=\s|$)"
)


class MakeEntrypointsTest(unittest.TestCase):
    def test_literal_python_entrypoints_exist(self):
        directory = Path(__file__).resolve().parent
        # The component examples and, when vendored, the conformance wrapper.
        makefiles = [
            root / "Makefile"
            for root in (directory, directory.parent, directory.parent.parent)
            if (root / "Makefile").is_file()
        ]
        self.assertTrue(makefiles, "no toolkit Makefile inspected")
        inspected = 0
        for makefile in makefiles:
            for entrypoint in PYTHON_COMMAND.findall(makefile.read_text()):
                with self.subTest(makefile=str(makefile), entrypoint=entrypoint):
                    self.assertTrue(
                        (makefile.parent / entrypoint).is_file(),
                        f"orphan Python command: {makefile}: {entrypoint}",
                    )
                inspected += 1
        self.assertGreater(inspected, 0, "no literal Python command inspected")


if __name__ == "__main__":
    unittest.main()
