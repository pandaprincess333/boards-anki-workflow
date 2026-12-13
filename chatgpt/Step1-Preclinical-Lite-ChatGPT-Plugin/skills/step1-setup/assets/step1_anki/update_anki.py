"""Refresh the local Anki export safely without writing to the live collection."""
import argparse
from contextlib import contextmanager
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


@contextmanager
def refresh_lock(folder, exam):
    # Same lock as the bundled exporter used by manual refresh.
    lock_path = folder / f".step{exam}-refresh.lock"
    if lock_path.is_symlink():
        raise ValueError("The refresh lock points outside the toolkit.")
    with lock_path.open("a+b") as lock:
        if os.name == "nt":
            import msvcrt
            if lock.tell() == 0:
                lock.write(b"\0")
                lock.flush()
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        yield


def paths(folder, exam):
    stem = f"export_anki_step{exam}"
    return (folder / (stem + ".py"), folder / "config.json",
            folder / f"anki_step{exam}_master.json",
            folder / ("_manifest_step1.json" if exam == 1 else "_manifest.json"))


def check_existing(folder, exam, files):
    exporter, config, master, manifest = files
    other = 3 - exam
    if folder.name.lower() == f"step{other}_anki" or (folder / f"anki_step{other}_master.json").exists():
        raise ValueError("This is the other exam's folder. Choose the intended Step toolkit.")
    for p in files:
        if p.is_symlink() or (p.exists() and not p.is_file()):
            raise ValueError("A toolkit file is linked or not a regular file. No export was replaced.")
    if not config.is_file():
        raise ValueError("This folder has no toolkit settings. Run the matching toolkit installer first.")
    if any(p != exporter for p in folder.glob("export_anki*.py")):
        raise ValueError("This folder uses a custom exporter. Use its existing refresh workflow instead.")
    if manifest.is_file():
        try:
            old = json.loads(manifest.read_bytes())
            identity = old.get("exporter", "")
        except (AttributeError, ValueError, TypeError):
            raise ValueError("The existing manifest could not be checked. Repair it through your existing refresh workflow.") from None
        if not isinstance(identity, str) or (
            identity
            and not (exam == 1 and identity == "export_anki_step1_s1-v2")
            and not re.fullmatch(re.escape(exporter.stem) + r"[ _]\d+(?:\.\d+){1,3}", identity)
        ):
            raise ValueError("This export uses a custom exporter. Use its original refresh workflow.")
    if not exporter.is_file():
        raise ValueError("The bundled exporter is missing. Run the matching toolkit installer first.")


def validate(master, manifest):
    raw = master.read_bytes()
    rows = json.loads(raw)
    metadata = json.loads(manifest.read_bytes())
    if not isinstance(rows, list) or not rows or not isinstance(metadata, dict):
        raise ValueError("No searchable notes were produced. Check which Anki profile is open.")
    ids = set()
    for row in rows:
        n = row.get("n") if isinstance(row, dict) else None
        if not isinstance(n, str) or not re.fullmatch(r"[0-9]+", n) or n in ids or not isinstance(row.get("t"), str):
            raise ValueError("The new export contains invalid or duplicate notes.")
        ids.add(n)
    if (metadata.get("notes") != len(rows) or metadata.get("sha256") != hashlib.sha256(raw).hexdigest()
            or metadata.get("source") != "AnkiConnect (live)"):
        raise ValueError("The new export could not be verified against its manifest.")
    stamp = metadata.get("exported_at")
    if not isinstance(stamp, str):
        raise ValueError("The new export has no valid timestamp.")
    when = dt.datetime.fromisoformat(stamp)
    if abs((dt.datetime.now(when.tzinfo) - when).total_seconds()) > 600:
        raise ValueError("The exporter did not create a current export.")
    return len(rows), stamp


def promote(staged, targets, temp):
    backups = {}
    for p in targets:
        if p.exists():
            backup = temp / (p.name + ".previous")
            shutil.copy2(p, backup)
            backups[p] = backup
    promoted = []
    try:
        for new, final in zip(staged, targets):
            os.replace(new, final)
            promoted.append(final)
    except OSError as err:
        try:
            for final in reversed(promoted):
                if final in backups:
                    os.replace(backups[final], final)
                else:
                    final.unlink()
        except OSError:
            raise ValueError("The refresh could not finish and automatic rollback failed. Check the local export before use.") from err
        raise


def update(folder, exam):
    files = paths(folder, exam)
    check_existing(folder, exam, files)
    exporter, config, final_master, final_manifest = files
    with refresh_lock(folder, exam):
        # Check again after locking in case a different refresh just completed.
        check_existing(folder, exam, files)
        with tempfile.TemporaryDirectory(prefix=".anki-refresh-", dir=folder) as temp:
            stage = Path(temp)
            for src in (exporter, config):
                shutil.copy2(src, stage / src.name)
            staged_exporter, _, staged_master, staged_manifest = paths(stage, exam)
            result = subprocess.run([sys.executable, str(staged_exporter)], cwd=stage,
                                    text=True, capture_output=True, timeout=600)
            if result.returncode:
                message = (result.stderr or result.stdout).casefold()
                if "could not reach ankiconnect" in message or "connection refused" in message:
                    raise ValueError("AnkiConnect did not respond. Open desktop Anki in the study profile; verify the add-on is enabled.")
                if "no searchable" in message or "no anking" in message:
                    raise ValueError(f"The open Anki profile returned no eligible Step {exam} notes. No export was replaced.")
                raise ValueError("The Anki exporter did not finish successfully. No export was replaced.")
            count, stamp = validate(staged_master, staged_manifest)
            promote((staged_master, staged_manifest), (final_master, final_manifest), stage)
    return count, stamp, final_master


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exam", required=True, type=int, choices=(1, 2))
    args = parser.parse_args()
    try:
        notes, timestamp, master = update(ROOT, args.exam)
    except subprocess.TimeoutExpired:
        print("REFRESH STOPPED: The Anki export took too long. The existing export was not replaced.", file=sys.stderr)
        return 1
    except (OSError, ValueError, KeyError, TypeError) as e:
        print("REFRESH STOPPED: " + str(e), file=sys.stderr)
        return 1
    print(f"Updated Step {args.exam} export: {notes:,} notes, {timestamp}, {master.name}. No Anki cards were changed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
