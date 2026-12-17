"""Write dist/drills.json: sections + drills (code, meta, expected output, dry-run trace).

Used by QBank (/pydrills) and by the video pipeline.  python3 tools/export.py
"""
import json
import sys

from drill import DRILLS, ROOT, all_drills, run, trace


def main() -> int:
    sections = []
    for sdir in sorted(p for p in DRILLS.iterdir() if p.is_dir()):
        readme = sdir / "README.md"
        title, blurb = sdir.name, ""
        if readme.exists():
            lines = readme.read_text().strip().splitlines()
            title = lines[0].lstrip("# ").strip()
            blurb = "\n".join(lines[1:]).strip().replace("`", "")  # plain text for cards
        sections.append({"id": sdir.name, "title": title, "blurb": blurb, "drills": []})
    by_id = {s["id"]: s for s in sections}
    vfile = ROOT / "videos.json"  # drill id -> {url, t, video}; written by the video pipeline after each upload
    videos = json.loads(vfile.read_text()) if vfile.exists() else {}
    failed = 0
    for d in all_drills():
        out, err = run(d)
        if err or d.errors or out.rstrip("\n") != d.expected:
            failed += 1
            print(f"skip (fails verify): {d.path.name}", file=sys.stderr)
            continue
        m = d.meta
        by_id[d.path.parent.name]["drills"].append({
            "id": m["id"], "title": m["title"], "section": m["section"],
            "tags": [t.strip() for t in m.get("tags", "").split(",") if t.strip()],
            "gotcha": m["gotcha"], "why": m.get("why", ""), "level": m.get("level", "core"), "runs": m.get("runs", "anywhere"),
            "code": d.code, "expected": d.expected, "trace": trace(d),
            "source": f"drills/{d.path.parent.name}/{d.path.name}",
            **({"video": videos[m["id"]]} if m["id"] in videos else {}),
        })
    data = {"version": 1, "sections": [s for s in sections if s["drills"]]}
    out = ROOT / "dist" / "drills.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(data, indent=1))
    n = sum(len(s["drills"]) for s in data["sections"])
    print(f"wrote {out} ({n} drills, {len(data['sections'])} sections, {failed} skipped)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
