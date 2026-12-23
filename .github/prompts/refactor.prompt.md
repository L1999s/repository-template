---
agent: agent
description: Refactor a focused area while preserving observable behavior
---

# Focused refactor

1. Confirm the requested scope and inspect the relevant code and existing tests.
2. Preserve observable behavior; do not mix feature work or bug fixes into the refactor.
3. Simplify only where the improvement is clear. Avoid speculative abstractions and unrelated cleanup.
4. Run the existing focused tests or checks before and after the change when available.
5. Review the diff and report what changed and what was verified.
