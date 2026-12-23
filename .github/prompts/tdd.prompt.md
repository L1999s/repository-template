---
agent: agent
description: Make a behavior change with focused tests and verification
---

# Focused test-driven change

Use this workflow for behavior changes when a relevant test can reasonably be written.

1. Inspect the project's test runner and nearby test patterns.
2. Add or adjust a focused test that describes the requested behavior; run it to confirm it detects the issue when practical.
3. Make the smallest implementation change that satisfies the test.
4. Rerun the focused test and the narrowest related checks.
5. Review the diff for unintended changes and report the commands and results.

Follow the repository's existing coverage requirements. Do not impose a new global coverage threshold. For documentation-only, formatting-only, or otherwise trivial changes, use proportionate verification instead of adding unnecessary tests.
