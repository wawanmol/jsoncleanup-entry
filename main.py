import os

ENTRY = """// JSON cleanup: keep the first record per id, sort by numeric id.
// One pass with a Set is O(n); the sort is O(n log n). Records are
// pushed unchanged, so every field survives exactly as read.
const fs = require('fs');
const records = JSON.parse(fs.readFileSync(0, 'utf8'));
const seen = new Set();
const kept = [];
for (const record of records) {
  if (!seen.has(record.id)) {
    seen.add(record.id);
    kept.push(record);
  }
}
// Compare with < and > instead of subtracting: subtraction can lose
// precision on large safe-integer ids, this cannot.
kept.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
process.stdout.write(JSON.stringify(kept));
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
