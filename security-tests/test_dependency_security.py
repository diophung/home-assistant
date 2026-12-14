"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import ast
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def pins(path, package):
    text = (ROOT / path).read_text(encoding="utf-8")
    pattern = rf"^\s*{re.escape(package)}\s*==\s*([^\s#;]+)"
    return re.findall(pattern, text, re.MULTILINE | re.IGNORECASE)


def setup_pin(path, package):
    tree = ast.parse((ROOT / path).read_text(encoding="utf-8"))
    prefix = package.lower() + "=="
    return [node.value[len(prefix):] for node in ast.walk(tree)
            if isinstance(node, ast.Constant) and isinstance(node.value, str)
            and node.value.lower().startswith(prefix)]


class DependencySecurity(unittest.TestCase):
    def test_requests_homeassistant_package_constraints_txt(self):
        values = pins("homeassistant/package_constraints.txt", "requests")
        self.assertTrue(values, "Missing requests homeassistant/package_constraints.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.32.5"))

    def test_aiohttp_homeassistant_package_constraints_txt(self):
        values = pins("homeassistant/package_constraints.txt", "aiohttp")
        self.assertTrue(values, "Missing aiohttp homeassistant/package_constraints.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.12.15"))

    def test_requests_req_all_txt(self):
        values = pins("requirements_all.txt", "requests")
        self.assertTrue(values, "Missing requests req_all.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.32.5"))

    def test_aiohttp_req_all_txt(self):
        values = pins("requirements_all.txt", "aiohttp")
        self.assertTrue(values, "Missing aiohttp req_all.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.12.15"))

    def test_numpy_req_all_txt(self):
        values = pins("requirements_all.txt", "numpy")
        self.assertTrue(values, "Missing numpy req_all.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.22.4"))

    def test_pyjwt_req_all_txt(self):
        values = pins("requirements_all.txt", "pyjwt")
        self.assertTrue(values, "Missing pyjwt req_all.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.10.1"))

    def test_websockets_req_all_txt(self):
        values = pins("requirements_all.txt", "websockets")
        self.assertTrue(values, "Missing websockets req_all.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("9.1"))

    def test_httplib2_req_all_txt(self):
        values = pins("requirements_all.txt", "httplib2")
        self.assertTrue(values, "Missing httplib2 req_all.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.22.0"))

    def test_psutil_req_all_txt(self):
        values = pins("requirements_all.txt", "psutil")
        self.assertTrue(values, "Missing psutil req_all.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.9.8"))

    def test_requests_setup(self):
        values = setup_pin("setup.py", "requests")
        self.assertTrue(values, "Missing requests setup")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.32.5"))

    def test_aiohttp_setup(self):
        values = setup_pin("setup.py", "aiohttp")
        self.assertTrue(values, "Missing aiohttp setup")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.12.15"))

    def test_numpy_req_test_all_txt(self):
        values = pins("requirements_test_all.txt", "numpy")
        self.assertTrue(values, "Missing numpy req_test_all.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.22.4"))

    def test_pyjwt_req_test_all_txt(self):
        values = pins("requirements_test_all.txt", "pyjwt")
        self.assertTrue(values, "Missing pyjwt req_test_all.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.10.1"))


if __name__ == "__main__":
    unittest.main()
