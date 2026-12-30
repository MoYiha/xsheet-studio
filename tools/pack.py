# -*- coding: utf-8 -*-
"""Build the separate downloads from this repository. Python 3.9+ and git, no packages.

  python tools/pack.py sync       copy the shared board (page + board.py) from notebridge-film to notebridge-game
  python tools/pack.py zip        dist/notebridge-film.zip, notebridge-game.zip, cel-editor.zip, all-in-one.zip
  python tools/pack.py branches   local branches notebridge-film, notebridge-game, cel-editor (push them yourself)

Only files that git tracks go into a package, taken from the last commit."""
import os, shutil, subprocess, sys, tempfile, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = ".claude/skills/"
FILM, GAME = SKILLS + "notebridge-film/", SKILLS + "notebridge-game/"
SHARED = ("board/", "scripts/")


def git(*a, env=None, data=None):
    return subprocess.run(["git", "-C", ROOT, *a], check=True, capture_output=True, input=data, env={**os.environ, **(env or {})}).stdout


def tracked():
    return [f for f in git("ls-tree", "-r", "-z", "--name-only", "HEAD").decode().split("\0") if f]


def packages():
    """package name -> {path in the package: path in this repository}"""
    files = tracked()
    def skill(home, example, *more):
        r = {f[len(home):]: f for f in files if f.startswith(home)}
        r.update({"example/" + f[len(example):]: f for f in files if f.startswith(example)})
        r.update({"LICENSE": "LICENSE"}); r.update(dict(more)); return r
    away = (FILM, GAME, SKILLS + "ai-film-workflow/", "examples/notebridge-", "tools/", "tests/test_board.py", "docs/notebridge", "docs/cel-editor", "README")
    cel = {f: f for f in files if not f.startswith(away)}
    cel["README.md"], cel["README.en.md"] = "docs/cel-editor.md", "docs/cel-editor.en.md"
    return {
        "notebridge-film": skill(FILM, "examples/notebridge-film/", ("film-workflow.md", SKILLS + "ai-film-workflow/SKILL.md")),
        "notebridge-game": skill(GAME, "examples/notebridge-game/"),
        "cel-editor": cel,
        "all-in-one": {f: f for f in files},
    }


def content(name, src):
    b = git("show", "HEAD:" + src)
    if name == "cel-editor" and src.startswith("docs/cel-editor"):       # these two pages move from docs/ to the top
        b = b.replace(b"](../", b"](./").replace(b'src="../', b'src="./')
        import re
        b = re.sub(rb"\]\((?!https?:|\./|#)([^)]+)\)", rb"](docs/\1)", b)
        b = b.replace(b"](docs/cel-editor.en.md)", b"](README.en.md)").replace(b"](docs/cel-editor.md)", b"](README.md)")
    return b


def sync():
    for d in SHARED:
        dst = os.path.join(ROOT, GAME, d); shutil.rmtree(dst, ignore_errors=True)
        shutil.copytree(os.path.join(ROOT, FILM, d), dst, ignore=shutil.ignore_patterns("__pycache__"))
    print("synced")


def zips():
    out = os.path.join(ROOT, "dist"); os.makedirs(out, exist_ok=True)
    for name, files in packages().items():
        p = os.path.join(out, name + ".zip")
        with zipfile.ZipFile(p, "w", zipfile.ZIP_DEFLATED) as z:
            for dst, src in sorted(files.items()):
                z.writestr(f"{name}/{dst}", content(name, src))
        print(p, f"{os.path.getsize(p) / 1e6:.1f} MB")


def branches():
    head = git("rev-parse", "--short", "HEAD").decode().strip()
    modes = {l.split("\t")[1]: l.split()[0] for l in git("ls-tree", "-r", "-z", "HEAD").decode().split("\0") if l}
    for name, files in packages().items():
        if name == "all-in-one": continue                                # that is main
        with tempfile.TemporaryDirectory() as t:
            env = {"GIT_INDEX_FILE": os.path.join(t, "index")}; rows = []
            for dst, src in files.items():
                blob = git("hash-object", "-w", "--stdin", data=content(name, src)).decode().strip()
                rows.append(f"{modes[src]} {blob}\t{dst}\n")
            git("update-index", "--add", "--index-info", env=env, data="".join(rows).encode())
            tree = git("write-tree", env=env).decode().strip()
        old = subprocess.run(["git", "-C", ROOT, "rev-parse", "-q", "--verify", f"refs/remotes/origin/{name}"], capture_output=True, text=True).stdout.strip()
        if old and git("rev-parse", old + "^{tree}").decode().strip() == tree:
            print(name, "unchanged"); continue
        c = git("commit-tree", tree, *(["-p", old] if old else []), "-m", f"{name}: built from {head}").decode().strip()
        git("update-ref", f"refs/heads/{name}", c); print(name, len(files), "files", c[:7])


if __name__ == "__main__":
    do = {"sync": sync, "zip": zips, "branches": branches}.get(sys.argv[1] if len(sys.argv) == 2 else "")
    do() if do else sys.exit(__doc__)
