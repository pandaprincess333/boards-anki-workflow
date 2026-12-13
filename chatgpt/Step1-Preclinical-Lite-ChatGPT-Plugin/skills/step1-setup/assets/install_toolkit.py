"""Install the study toolkit, preserving personal data and existing settings."""

import argparse
import json
import os
import stat
import tempfile
from pathlib import Path

FOLDER = "step1_anki"
SOURCE = Path(__file__).resolve().parent / FOLDER
SEARCH = "search_deck_step1.py"
EXPORT = "export_anki_step1.py"
MASTER = "anki_step1_master.json"
MANIFEST = "_manifest_step1.json"


def merge(current, defaults):
    for key, value in defaults.items():
        if key not in current:
            current[key] = value
        elif isinstance(current[key], dict) and isinstance(value, dict):
            merge(current[key], value)


def read_object(path):
    result = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(result, dict):
        raise ValueError(f"{path.name} must hold a JSON object.")
    return result


def write(path, data, mode):
    if path.is_file() and path.read_bytes() == data:
        if os.name != "nt":
            path.chmod(mode)
        return
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
            tmp = Path(f.name)
            f.write(data)
        tmp.chmod(mode)
        os.replace(tmp, path)
    finally:
        if tmp is not None and tmp.exists():
            tmp.unlink()


def install(destination):
    folder = destination.expanduser().resolve()
    if folder == SOURCE.resolve():
        raise ValueError("Choose your study folder as the destination.")
    if folder.exists() and any(folder.iterdir()) and not any(
        (folder / name).is_file() for name in (SEARCH, MASTER, EXPORT, MANIFEST)
    ) and not list(folder.glob("export_anki*.py")) and not list(folder.glob("anki_*.json")):
        raise ValueError("Choose an empty folder or your existing " + FOLDER + " folder.")
    # Keep the two exams separate even if a custom exporter is present.
    other = "step2" if "step1" in FOLDER else "step1"
    if (folder / f"anki_{other}_master.json").exists() or folder.name.lower() == other + "_anki":
        raise ValueError("This is the other exam's toolkit. Choose a separate folder.")
    defaults = read_object(SOURCE / "config.json")
    cfg = folder / "config.json"
    settings = read_object(cfg) if cfg.exists() else {}
    before = json.dumps(settings)
    merge(settings, defaults)
    custom = any(p.name != EXPORT for p in folder.glob("export_anki*.py"))
    manifest = folder / MANIFEST
    if manifest.is_file():
        exporter = str(read_object(manifest).get("exporter") or "")
        custom = custom or bool(exporter and exporter.split(" ")[0] != EXPORT[:-3] and not
                                ("step1" in FOLDER and exporter.startswith("export_anki_step1_s1-")))
    # A fixed list prevents a toolkit folder from accidentally redistributing personal exports.
    names = ['update_anki.py', 'ANKI-GUIDE.txt', 'LICENSE', 'Make-Step1-Matches.bat', 'Make-Step1-Matches.command', 'Refresh-Step1-Export.bat', 'Refresh-Step1-Export.command', 'anki_text.py', 'check_reply.py', 'course_search.py', 'courses/COURSE-FILES.txt', 'export_anki_step1.py', 'make_study_packet.py', 'search_deck_step1.py']
    skip = {EXPORT, "Refresh-Step1-Export.command", "Refresh-Step1-Export.bat"} if custom else set()
    files = [(name, (SOURCE / name).read_bytes()) for name in names if name not in skip]
    folder.mkdir(parents=True, exist_ok=True)
    for name, data in files:
        if name.startswith("courses/") and (folder / name).exists():
            continue
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        write(folder / name, data, 0o755 if name.endswith(".command") else 0o644)
    if not cfg.exists() or before != json.dumps(settings):
        write(cfg, (json.dumps(settings, ensure_ascii=False, indent=2) + "\n").encode(),
              stat.S_IMODE(cfg.stat().st_mode) if cfg.exists() else 0o600)
    if custom:
        print("Custom exporter detected. Continue using your existing refresh.")
    # Seed project guidance once; never overwrite the user's project rules.
    default_guide = (SOURCE / "BOARDS-ANKI-AGENTS.md").read_bytes()
    try:
        with (folder / "AGENTS.md").open("xb") as f:
            f.write(default_guide)
    except FileExistsError:
        if not (folder / "AGENTS.md").is_symlink() and (folder / "AGENTS.md").is_file() and (folder / "AGENTS.md").read_bytes() == default_guide:
            pass
        else:
            try:
                with (folder / "BOARDS-ANKI-AGENTS.md").open("xb") as f:
                    f.write(default_guide)
            except FileExistsError:
                pass
            print("Existing AGENTS.md kept. Review BOARDS-ANKI-AGENTS.md to merge local Codex instructions.")
    print("Study folder:", folder)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--destination", type=Path, default=Path.home() / "Documents" / FOLDER)
    try:
        install(parser.parse_args().destination)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Setup could not finish: {exc}\n")
