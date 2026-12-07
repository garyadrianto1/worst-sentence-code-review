import os
from pathlib import Path

ENTRY = "Your migration drops the users table and recreates it empty, which I respect, but the deploy is in nine minutes."


def resolve_output_dir():
    import os
    from pathlib import Path

    _candidate = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        _candidate.mkdir(parents=True, exist_ok=True)
        _probe = _candidate / ".makefun_write_probe"
        _probe.write_text("", encoding="utf-8")
        _probe.unlink()
        return _candidate
    except OSError:
        return Path.cwd()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir)
    return Path("/output")


def main():
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
