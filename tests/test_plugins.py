import copy
import json
import os
import pathlib
import re
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
PLUGIN = ROOT / CATALOG["plugins"][0]["path"]
TEXT = PLUGIN.read_text(encoding="utf-8")
LINES = [x.strip() for x in TEXT.splitlines() if x.strip()]
JQ = os.environ.get("JQ_BIN") or shutil.which("jq")
INIT = next(x for x in LINES if "response.json.jq(" in x)
TANX = next(x for x in LINES if x.endswith(" reject"))
JQ_EXPR = json.loads(INIT.split("response.json.jq(", 1)[1][:-1])
INIT_REGEX = re.search(r"~= /(.*)/i then", INIT).group(1)
TANX_REGEX = TANX.rsplit(" ", 1)[0]
FIXTURE = json.loads((ROOT / "tests/fixtures/coolapk-init.json").read_text(encoding="utf-8"))


def apply_jq(payload):
    if not JQ:
        raise AssertionError("jq required; install jq or set JQ_BIN")
    r = subprocess.run([JQ, "-c", JQ_EXPR], input=json.dumps(payload, ensure_ascii=False),
                       text=True, encoding="utf-8", capture_output=True, check=True)
    return json.loads(r.stdout)


class CatalogTests(unittest.TestCase):
    def test_catalog_covers_all_plugins(self):
        paths = [p["path"] for p in CATALOG["plugins"]]
        self.assertEqual(len(paths), len(set(paths)))
        actual = {p.relative_to(ROOT).as_posix() for p in (ROOT / "plugins").glob("*.lpx")}
        self.assertEqual(set(paths), actual)
        for p in CATALOG["plugins"]:
            self.assertRegex(p["version"], r"^\d+\.\d+\.\d+$")
            self.assertIn("/main/" + p["path"], p["url"])

    def test_mitm_only_two_exact_hosts(self):
        self.assertEqual(next(x for x in LINES if x.startswith("hostname =")).split("=", 1)[1].strip().split(", "),
                         ["api.coolapk.com", "sdk-config.tanx.com"])

    def test_only_two_rewrites(self):
        section = TEXT.split("[Rewrite]", 1)[1].split("[MitM]", 1)[0]
        self.assertEqual(len([x for x in section.splitlines() if x.strip()]), 2)


class CoolApkTests(unittest.TestCase):
    def test_removes_only_ad_keys(self):
        expected = copy.deepcopy(FIXTURE)
        expected["data"][0]["extraDataArr"] = {
            "Useful.Feature": True, "Another.Setting": 17, "Unrelated.Ad.Config": False
        }
        self.assertEqual(apply_jq(FIXTURE), expected)

    def test_empty_data_unchanged(self):
        self.assertEqual(apply_jq({"data": []}), {"data": []})

    def test_non_array_data_unchanged(self):
        for data in (None, {"arbitrary": 1}, "ok"):
            self.assertEqual(apply_jq({"data": data}), {"data": data})

    def test_card_with_non_object_config_unchanged(self):
        payload = {"data": [{"extraDataArr": None}, {"extraDataArr": []}, {"entityId": 42}]}
        self.assertEqual(apply_jq(payload), payload)

    def test_tanx_path_exact(self):
        base = "https://sdk-config.tanx.com/requestConfigV2"
        for url in (base, base + "?test=1"):
            self.assertIsNotNone(re.search(TANX_REGEX, url))
        for url in (base + "Other", "https://other.tanx.com/requestConfigV2",
                    "https://sdk-config.tanx.com.evil.example/requestConfigV2",
                    "https://sdk-config.tanx.com/other"):
            self.assertIsNone(re.search(TANX_REGEX, url))

    def test_no_page_or_home_rewrite(self):
        self.assertIsNotNone(re.search(INIT_REGEX, "https://api.coolapk.com/v6/main/init?foo=1", re.I))
        for url in ("https://api.coolapk.com/v6/page/dataList?title=synthetic",
                    "https://api.coolapk.com/v6/main/indexV8",
                    "https://api.coolapk.com/v6/main/initOther",
                    "https://api.coolapk.com/v6/account/loadConfig"):
            self.assertIsNone(re.search(INIT_REGEX, url, re.I))
            self.assertIsNone(re.search(TANX_REGEX, url))


if __name__ == "__main__":
    unittest.main()
