import os

ENTRY = """// JSON cleanup: keep the first record per id, sort by numeric id.
// One Set pass dedupes in O(n); the sort is O(n log n).
const fs = require('fs');
const records = JSON.parse(fs.readFileSync(0, 'utf8'));
const seen = new Set();
let kept = 0;
for (const record of records) {
  const before = seen.size;
  seen.add(record.id); // add + size check: one hash lookup, not has + add
  // Compact in place: kept never passes the read position, so this
  // only overwrites slots that were already consumed.
  if (seen.size !== before) records[kept++] = record;
}
records.length = kept;
// Compare with < and > instead of subtracting: subtraction can lose
// precision on large safe-integer ids, this cannot.
records.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
process.stdout.write(JSON.stringify(records));
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
