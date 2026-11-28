"""Regenerate browser snapshot from the canonical UTF-8 datasets."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))

def main():
    payload = "const LEXICON = " + json.dumps(read("lexicon_v2.json"), ensure_ascii=False, separators=(",", ":")) + ";\n"
    payload += "const COMMANDS = " + json.dumps(read("commands_v2.json"), ensure_ascii=False, separators=(",", ":")) + ";\n"
    (ROOT / "demo" / "data.js").write_text(payload, encoding="utf-8")

if __name__ == "__main__":
    main()
