"""Build the directory upload from the versioned plugin files."""

import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]


def main():
    manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    interface = manifest["extensions"]["com.openai"]["interface"]
    icons = {ROOT / interface[field] for field in ("logo", "composerIcon")}
    skill_files = sorted(path for path in (ROOT / "skills").rglob("*") if path.is_file())
    files = [ROOT / "plugin.json", ROOT / "mcp.json", *sorted(icons), *skill_files]

    destination = ROOT / "dist" / f"{manifest['name']}-{manifest['version']}.zip"
    destination.parent.mkdir(exist_ok=True)
    with ZipFile(destination, "w", compression=ZIP_DEFLATED) as package:
        for path in files:
            package.write(path, path.relative_to(ROOT).as_posix())
    print(destination)


if __name__ == "__main__":
    main()
