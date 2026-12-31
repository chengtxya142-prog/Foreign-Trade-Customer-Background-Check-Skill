"""Build dist/Foreign-Trade-Customer-Background-Check-Model-<VERSION>.zip with a single top-level foreign-trade-customer-background-check-skill/ folder (Agent Skills layout)."""
import pathlib, sys, zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "foreign-trade-customer-background-check-skill"
SKIP_DIRS = {"__pycache__", ".git"}
SKIP_SUFFIXES = {".pyc", ".pyo"}


def main() -> int:
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    skill_md = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    if f'version: "{version}"' not in skill_md:
        print(f"SKILL.md metadata version does not match VERSION {version}", file=sys.stderr)
        return 1
    out = ROOT / "dist" / f"Foreign-Trade-Customer-Background-Check-Model-{version}.zip"
    out.parent.mkdir(exist_ok=True)
    files = sorted(
        p for p in SKILL.rglob("*")
        if p.is_file() and not (set(p.relative_to(SKILL).parts) & SKIP_DIRS) and p.suffix not in SKIP_SUFFIXES
    )
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for p in files:
            arc = "foreign-trade-customer-background-check-skill/" + p.relative_to(SKILL).as_posix()
            info = zipfile.ZipInfo(arc, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, p.read_bytes())
    print(f"{out.relative_to(ROOT)}: {len(files)} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
