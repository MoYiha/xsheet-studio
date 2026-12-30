# -*- coding: utf-8 -*-
"""Review board: approvals follow the files, notes survive, nothing outside the folder is served."""
import http.client, json, os, re, runpy, shutil, tempfile, threading, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, ".claude", "skills", "film-review-board")
B = runpy.run_path(os.path.join(SKILL, "scripts", "board.py"))


class TestBoard(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(); self.dir = os.path.join(self.tmp, "film")
        shutil.copytree(os.path.join(ROOT, "examples", "review-board"), self.dir, ignore=shutil.ignore_patterns("board.state*"))
        with open(os.path.join(self.tmp, "secret.jpg"), "wb") as f: f.write(b"x")
        self.srv = B["Server"](("127.0.0.1", 0), None); self.port = self.srv.server_address[1]
        self.srv.RequestHandlerClass = B["make_handler"](self.dir, f"127.0.0.1:{self.port}")
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def tearDown(self):
        self.srv.shutdown(); self.srv.server_close(); shutil.rmtree(self.tmp)

    def ask(self, method, path, body=None, **head):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        if method == "POST": head.setdefault("Origin", f"http://127.0.0.1:{self.port}")
        c.request(method, path, json.dumps(body) if body is not None else None, head); r = c.getresponse(); d = r.read(); c.close()
        return r.status, d

    def scene(self, i=1):
        return json.loads(self.ask("GET", "/api/board")[1])["board"]["scenes"][i]

    def approve(self, on=True, stamp=None):
        return self.ask("POST", "/api/approve", {"scene": "s02", "step": "prompt", "on": on, "stamp": stamp or self.scene()["stamps"]["prompt"]})[0]

    def test_example_is_complete(self):
        for name in ("review-board", "review-board-game"):
            self.assertEqual(B["check"](os.path.join(ROOT, "examples", name)), [])

    def test_new_boards_for_film_and_game(self):
        for game in (False, True):
            d = os.path.join(self.tmp, f"new{game}"); B["new"](d, game); self.assertEqual(B["check"](d), [])
            with open(os.path.join(d, "board.json"), encoding="utf-8") as f: b = json.load(f)
            self.assertEqual("plan" in b.get("steps", []), game)

    def test_approval_ends_when_the_prompt_changes(self):
        rev = json.loads(self.ask("GET", "/api/board")[1])["board"]["rev"]
        self.assertEqual(self.approve(), 200); self.assertEqual(self.scene()["steps"]["prompt"], "ok")
        self.assertEqual(json.loads(self.ask("GET", "/api/board")[1])["board"]["rev"], rev, "an approval is not a new version")
        old = self.scene()["stamps"]["prompt"]
        with open(os.path.join(self.dir, "prompts", "s02.txt"), "a", encoding="utf-8") as f: f.write("more")
        self.assertEqual(self.scene()["steps"]["prompt"], "review")
        self.assertEqual(self.approve(stamp=old), 409, "the page showed the old text")

    def test_approval_still_follows_the_file_after_the_agent_wrote_ok(self):
        self.approve(); p = os.path.join(self.dir, "board.json")
        with open(p, encoding="utf-8") as f: b = json.load(f)
        b["scenes"][1]["steps"]["prompt"] = "ok"
        with open(p, "w", encoding="utf-8") as f: json.dump(b, f)
        self.assertEqual(self.scene()["steps"]["prompt"], "ok"); self.assertEqual(self.scene()["fresh_ok"], [])
        with open(os.path.join(self.dir, "prompts", "s02.txt"), "a", encoding="utf-8") as f: f.write("more")
        self.assertEqual(self.scene()["steps"]["prompt"], "review")
        self.approve(); self.approve(on=False); self.assertEqual(self.scene()["steps"]["prompt"], "review")

    def test_check_finds_what_would_break_the_page(self):
        p = os.path.join(self.dir, "board.json")
        with open(p, encoding="utf-8") as f: b = json.load(f)
        b["groups"] = [{"title": "A", "scenes": ["s01", "nope"]}]
        b["scenes"][2]["blocks"] = [{"type": "images"}, {"type": "table"}, {"type": "video"}, {"type": "link", "href": "a.txt"}]
        with open(p, "w", encoding="utf-8") as f: json.dump(b, f)
        self.assertEqual(len(B["check"](self.dir)), 7)

    def test_approval_can_be_taken_back(self):
        self.approve(); self.assertEqual(self.approve(on=False), 200); self.assertEqual(self.scene()["steps"]["prompt"], "review")

    def test_note_reply_and_reopen(self):
        n = {"id": "a", "scene": "s01", "src": "media/hello.mp4", "t": 2.5, "x": .1, "y": .2, "text": "slower", "evil": 1}
        self.assertEqual(self.ask("POST", "/api/note", n)[0], 200); B["reply"](self.dir, 1, "slower now")
        got = json.loads(self.ask("GET", "/api/board")[1])["notes"][0]
        self.assertEqual((got["status"], got["reply"], "evil" in got), ("done", "slower now", False))
        self.ask("POST", "/api/note", {**n, "text": "still too fast"})
        self.assertEqual(json.loads(self.ask("GET", "/api/board")[1])["notes"][0]["status"], "open")

    def test_only_media_inside_the_folder(self):
        for p in ("/m/board.json", "/m/../secret.jpg", "/m/%2e%2e/secret.jpg", "/m/..%5csecret.jpg", "/m/prompts/s02.txt"):
            self.assertEqual(self.ask("GET", p)[0], 404, p)
        with open(os.path.join(self.dir, "media", "hello.mp4"), "rb") as f: first = f.read(10)
        self.assertEqual(self.ask("GET", "/m/media/hello.mp4", Range="bytes=0-9"), (206, first))

    def test_other_sites_are_refused(self):
        self.assertEqual(self.ask("POST", "/api/note", {"id": "x"}, Origin="http://evil.test")[0], 403)
        self.assertEqual(self.ask("GET", "/api/board", Host="evil.test")[0], 403)

    def test_all_languages_have_all_words(self):
        with open(os.path.join(SKILL, "board", "i18n.js"), encoding="utf-8") as f: t = f.read()
        keys = [set(re.findall(r"[{,](\w+):['\"]", line)) for line in t.splitlines() if re.match(r"(en|'zh-..'):", line)]
        self.assertEqual(len(keys), 3); self.assertEqual(keys[0], keys[1]); self.assertEqual(keys[0], keys[2])


if __name__ == "__main__":
    unittest.main()
