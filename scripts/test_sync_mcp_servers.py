import os
import pathlib
import tempfile
import unittest

import sync_mcp_servers as sync


def server(domain, verification):
    return sync.build_server_entry(
        {"domain": domain, "title": domain, "card_url": f"https://{domain}/card.json",
         "handshake_ok": verification == "ok", "all_failed": verification == "failed"}, {})


class ReadmeTest(unittest.TestCase):
    def setUp(self):
        self.home = os.getcwd()
        self.dir = tempfile.TemporaryDirectory()
        os.chdir(self.dir.name)

    def tearDown(self):
        os.chdir(self.home)
        self.dir.cleanup()

    def test_pages_give_the_date_and_the_counts_of_the_data(self):
        servers = [server("a.com", "ok"), server("b.com", "ok"), server("c.com", "failed"), server("d.com", "?")]
        sync.write_readme(servers, 462308, "2026-09-29T17:02:38.727794+00:00")
        text = pathlib.Path("README.md").read_text(encoding="utf-8")
        self.assertIn("**The data are from 29 September 2026.** The list has 4 websites.", text)
        self.assertIn("| 🟢 Answered | 2 |", text)
        self.assertIn("| 🔴 No answer | 1 |", text)
        self.assertIn("| 🟡 Not confirmed | 1 |", text)
        self.assertIn("462,308 websites", text)
        self.assertIn("## The first 2 that answered", text)
        pages = "".join(f.read_text(encoding="utf-8") for f in pathlib.Path("directory").glob("*.md"))
        for domain, mark in [("a.com", "🟢 Answered"), ("c.com", "🔴 No answer"), ("d.com", "🟡 Not confirmed")]:
            row = next(line for line in pages.splitlines() if line.startswith(f"| **[{domain}]"))
            self.assertIn(mark, row)
        self.assertIn("Data of 29 September 2026", pages)

    def test_one_is_not_plural(self):
        self.assertEqual(sync.count_of(1, "server"), "1 server")
        self.assertEqual(sync.count_of(1271, "server"), "1,271 servers")


if __name__ == "__main__":
    unittest.main()
