import argparse
import json
from pathlib import Path


def clean_metadata(metadata):
    for widget in metadata.get("widgets", {}).values():
        if isinstance(widget, dict):
            widget.setdefault("state", {})


def main():
    parser = argparse.ArgumentParser(description="Repair missing notebook widget state")
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", nargs="?", type=Path)
    args = parser.parse_args()
    source = args.source
    if source.suffix.lower() != ".ipynb":
        parser.error("expected an .ipynb source")
    destination = args.destination or source.with_name(source.stem + "_fixed.ipynb")
    if destination.exists() and destination.samefile(source):
        parser.error("output must differ from the source")

    notebook = json.loads(source.read_text(encoding="utf-8"))
    clean_metadata(notebook.get("metadata", {}))
    for cell in notebook["cells"]:
        clean_metadata(cell.get("metadata", {}))

    destination.write_text(json.dumps(notebook, indent=2) + "\n", encoding="utf-8")
    print(f"Cleaned notebook saved to {destination}")


if __name__ == "__main__":
    main()
