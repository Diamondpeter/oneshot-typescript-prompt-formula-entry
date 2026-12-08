"""One-Shot TypeScript Prompt Formula.

Writes a reusable, paste-ready prompt formula to /output/entry.txt.
The formula is a structured one-shot prompt a developer hands to an AI
coding agent to ship a clean, zero-bug TypeScript app in a single pass.
Its named parts, in order: role, deliverable, types and interfaces first,
constraints and edge cases, one concrete example, and a self-check step
with proof before the app is called shipped. Placeholders [APP], [STACK],
[FEATURES] and [CORE BEHAVIOURS] adapt it to any project.
"""

import os

FORMULA = (
    "You are a senior TypeScript engineer. In one pass, build [APP] with "
    "[STACK]. 1. Deliverable: a clean, zero-bug, runnable app that does "
    "[FEATURES]. 2. Types first: define all interfaces and types before "
    "any logic; strict mode on, no `any`, no `as` casts, no `@ts-ignore`. "
    "3. Constraints: small pure modules, every function typed, every "
    "error handled explicitly, no silent catches, no TODOs left. "
    "4. Example: if [APP] is a todo app, model Task { id, title, done } "
    "with a pure toggleTask and a test for toggling twice. 5. Verify: "
    "write tests for [CORE BEHAVIOURS] first, then run `npm run build`, "
    "`npm run lint`, `npm test` until zero errors; show the outputs and a "
    "requirement-to-code checklist before calling it shipped. Fix causes, "
    "never checks. Parameters: [APP], [STACK], [FEATURES], "
    "[CORE BEHAVIOURS]."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = FORMULA
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"formula must be 1-1000 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("formula must not be only whitespace")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Round-trip check: what landed on disk must be exactly the formula.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise ValueError("round-trip mismatch: entry.txt differs from formula")
    print(f"wrote {len(encoded)} bytes ({len(text)} chars) to {path}")


if __name__ == "__main__":
    main()
