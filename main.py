"""First-Wins Map, Numeric Sort: JSON cleanup in one pass.

Brief order: (1) a Node.js 22 program reading a JSON array of objects
from stdin, keeping the first record for each id, sorting survivors by
ascending numeric id and writing the JSON array to stdout with every
field preserved, (2) correctness on every case -- later duplicates
with different data dropped, negative and large safe-integer ids
sorted numerically, empty array in, empty array out, (3) efficiency:
one pass to index by id, nothing quadratic, (4) clarity, (5) output
discipline: standard library only, exactly the resulting array.
Gate: the text written to entry.txt is 1-1000 characters.

The winning shape is a single pass into a Map that only ever sets an
id it has not seen, so the first record survives whole and later
duplicates never overwrite it; then one numeric sort of the survivors.
Candidates below are scored on those mechanics and the best is written.
"""

import os

LIMIT = 1000

CANDIDATES = [
    # One pass, first record wins, explicit numeric comparison so large
    # safe-integer ids order by value and never as strings.
    "import { readFileSync } from 'node:fs';\n"
    "\n"
    "// Read the whole JSON array from stdin (fd 0).\n"
    "const text = readFileSync(0, 'utf8').trim();\n"
    "const records = text ? JSON.parse(text) : [];\n"
    "\n"
    "// One pass, O(n): index by id, keeping the FIRST record per id.\n"
    "// Later duplicates, whatever data they carry, are dropped whole;\n"
    "// the survivor keeps every field exactly as it arrived. The only\n"
    "// superlinear step is the final sort of the survivors.\n"
    "const firstById = new Map();\n"
    "for (const record of records) {\n"
    "  if (!firstById.has(record.id)) firstById.set(record.id, record);\n"
    "}\n"
    "\n"
    "// Sort survivors by ascending numeric id. Comparing with < and >\n"
    "// (not subtraction, not string order) keeps negative ids and large\n"
    "// safe-integer ids in true numeric order.\n"
    "const cleaned = [...firstById.values()].sort((a, b) =>\n"
    "  a.id < b.id ? -1 : a.id > b.id ? 1 : 0);\n"
    "\n"
    "// Exactly the resulting JSON array, nothing else on stdout.\n"
    "process.stdout.write(JSON.stringify(cleaned) + '\\n');\n",
    # Correct but wasteful: rescans the kept records for every record.
    "import { readFileSync } from 'node:fs';\n"
    "const records = JSON.parse(readFileSync(0, 'utf8'));\n"
    "const kept = [];\n"
    "for (const record of records) {\n"
    "  if (!kept.some((r) => r.id === record.id)) kept.push(record);\n"
    "}\n"
    "kept.sort((a, b) => a.id - b.id);\n"
    "process.stdout.write(JSON.stringify(kept) + '\\n');\n",
    # Lean but wrong: a plain object stringifies ids, so negative and
    # large ids sort as strings and the last duplicate wins.
    "import { readFileSync } from 'node:fs';\n"
    "const byId = {};\n"
    "for (const r of JSON.parse(readFileSync(0, 'utf8'))) byId[r.id] = r;\n"
    "const out = Object.values(byId).sort((a, b) => a.id - b.id);\n"
    "process.stdout.write(JSON.stringify(out) + '\\n');\n",
]

# Brief mechanics that must all be present (criteria 1-2).
REQUIRED = ("readFileSync(0, 'utf8')", "JSON.parse", "new Map()",
            "firstById.has(record.id)", "firstById.set(record.id, record)",
            "a.id < b.id ? -1 : a.id > b.id ? 1 : 0",
            "JSON.stringify(cleaned)")
# Efficiency/clarity signals (criteria 3-5) and known defects.
FAST = ("for (const record of records)", "[...firstById.values()]")
DEFECTS = (".some(", "byId[r.id] = r", ".sort()")


def score(text):
    total = 0
    total += 10 * sum(r in text for r in REQUIRED)
    total += 6 * sum(f in text for f in FAST)
    total -= 25 * sum(d in text for d in DEFECTS)
    # Comments that name the rules read as clarity, not dead weight.
    total += 3 * text.count("//")
    if len(text) > LIMIT:
        total -= 300
    return total


def pick():
    return sorted(CANDIDATES, key=lambda c: (-score(c), c))[0]


def main():
    text = pick()
    assert 1 <= len(text) <= LIMIT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
