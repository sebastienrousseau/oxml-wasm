#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Exercise check-readme.py on fixtures, then on the real README."""
from pathlib import Path
import importlib.util
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("check_readme", ROOT / "scripts/check-readme.py")
check_readme = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check_readme)


def readme(headings, extra=""):
    body = "\n\n".join(f"## {h}\n\ntext" for h in headings)
    return f'<h1 align="center">demo</h1>\n\n{extra}\n\n{body}\n'


class CheckReadme(unittest.TestCase):
    def required(self):
        return check_readme.required_headings("demo")

    def test_template_order_passes(self):
        self.assertEqual(check_readme.problems(readme(self.required())), [])

    def test_missing_heading_fails(self):
        headings = [h for h in self.required() if h != "Stability guarantees"]
        self.assertIn("missing heading: Stability guarantees",
                      check_readme.problems(readme(headings)))

    def test_extra_heading_fails(self):
        headings = self.required() + ["FAQ"]
        self.assertIn("unexpected heading: FAQ", check_readme.problems(readme(headings)))

    def test_order_fails(self):
        headings = self.required()
        headings[1], headings[2] = headings[2], headings[1]
        self.assertIn("required headings are out of order",
                      check_readme.problems(readme(headings)))

    def test_unresolved_token_fails(self):
        text = readme(self.required(), extra="{{PROJECT_NAME}}")
        self.assertIn("unresolved template variable: {{PROJECT_NAME}}",
                      check_readme.problems(text))

    def test_token_inside_code_is_allowed(self):
        text = readme(self.required(), extra="`{{PROJECT_NAME}}`")
        self.assertEqual(check_readme.problems(text), [])

    def test_missing_h1_fails(self):
        self.assertEqual(check_readme.problems("## Contents\n"),
                         ['centered <h1 align="center"> project title missing'])

    def test_repository_readme_passes(self):
        text = (ROOT / "README.md").read_text()
        self.assertEqual(check_readme.problems(text), [])


if __name__ == "__main__":
    unittest.main()
