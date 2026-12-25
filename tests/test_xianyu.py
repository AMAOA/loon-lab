import fnmatch
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/Xianyu-HTTPDNS-Fix.lpx"
TEXT = PLUGIN.read_text(encoding="utf-8")
RULE = next(x for x in TEXT.splitlines() if x.startswith("AND,"))
PATTERN = re.search(r'URL-REGEX,"([^"]+)"', RULE).group(1)
UA_PATTERN = re.search(r'USER-AGENT,"([^"]+)"', RULE).group(1)
UA = "%E9%97%B2%E9%B1%BC/synthetic CFNetwork"


def matches(url, user_agent=UA):
    return bool(re.search(PATTERN, url) and fnmatch.fnmatchcase(user_agent, UA_PATTERN))


class XianyuTests(unittest.TestCase):
    def test_explicit_and_implicit_port(self):
        for url in ("http://59.82.1.2:80/amdc/mobileDispatch",
                    "http://59.82.3.4/amdc/mobileDispatch",
                    "http://59.82.5.6:80/amdc/mobileDispatch?test=1"):
            self.assertTrue(matches(url))

    def test_other_apps_never_match(self):
        self.assertFalse(matches("http://59.82.1.2:80/amdc/mobileDispatch", "OtherApp/1.0"))
        self.assertFalse(matches("http://59.82.1.2:80/amdc/mobileDispatch", ""))
        self.assertFalse(matches("http://59.82.1.2:80/amdc/mobileDispatch", "AliApp(TB/1.0)"))

    def test_unrelated_destinations_untouched(self):
        for url in ("https://59.82.1.2/amdc/mobileDispatch",
                    "http://59.82.1.2:8080/amdc/mobileDispatch",
                    "http://59.82.1.2:80/amdc/mobileDispatchOther",
                    "http://59.83.1.2:80/amdc/mobileDispatch",
                    "http://59.82.1.2.evil.example/amdc/mobileDispatch",
                    "https://acs.m.goofish.com/gw/mtop.idle.user.page.my.adapter/1.0",
                    "https://acs.m.goofish.com/gw/synthetic.login/1.0"):
            self.assertFalse(matches(url))

    def test_no_mitm_scripts_or_rewrites(self):
        self.assertNotIn("[MitM]", TEXT)
        self.assertNotIn("[Script]", TEXT)
        self.assertNotIn("[Rewrite]", TEXT)
        self.assertEqual(sum(x.startswith("AND,") for x in TEXT.splitlines()), 1)
        self.assertTrue(RULE.endswith(",REJECT"))


if __name__ == "__main__":
    unittest.main()
