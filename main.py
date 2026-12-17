"""Write the Node.js JSON cleanup program to /output/entry.txt.

The program reads a JSON array of objects from stdin, keeps the first
record for each id, sorts the survivors by ascending numeric id, and
writes the resulting JSON array to stdout with every field preserved.
"""

import hashlib
import os

ENTRY = """// JSON cleanup: keep the first record per id, sort by numeric id.
import { readFileSync } from "node:fs";

const records = JSON.parse(readFileSync(0, "utf8"));

// First record wins: later duplicates never replace it.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Compare ids directly (not a.id - b.id) so ordering stays exact
// for negative and large safe-integer ids.
const sorted = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id),
);

process.stdout.write(JSON.stringify(sorted) + "\\n");
"""


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate is 1-1000")
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open("/output/entry.txt", "wb") as handle:
        handle.write(data)
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote /output/entry.txt: {len(ENTRY)} chars, sha256 {digest}")


if __name__ == "__main__":
    main()
