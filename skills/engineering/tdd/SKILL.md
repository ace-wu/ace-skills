---
name: tdd
description: Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests.
---

# Test-Driven Development

TDD is the red → green loop. This skill is the reference that makes that loop produce tests worth keeping: what a good test is, where tests go, the anti-patterns, and the rules of the loop. Every section applies on every cycle: consult them before and during the loop, not after.

When exploring the codebase, read `GLOSSARY.md` (if it exists) so test names and interface vocabulary match the project's domain language, and respect ADRs in the area you're touching.

## What a good test is

Tests verify behavior through public interfaces, not implementation details. Code can change entirely; tests shouldn't. A good test reads like a specification: "user can checkout with valid cart" tells you exactly what capability exists, and it survives refactors because it doesn't care about internal structure.

See [tests.md](tests.md) for examples and [mocking.md](mocking.md) for mocking guidelines.

## Test interfaces: where tests go

A **test interface** is the public interface a test drives and observes behavior through, without reaching inside. Tests live at test interfaces, never against internals. Not to be confused with a **seam** (`codebase-design`): a place where one adapter can be swapped for another.

**Test only at pre-agreed test interfaces.** No test is written at an unconfirmed test interface. You can't test everything, so agreeing the test interfaces up front is how testing effort lands on the critical paths and complex logic instead of every edge case.

- **Run on its own** (`/tdd`): before writing any test, write down the test interfaces under test and confirm them with the user. Ask: "What's the public interface, and which test interfaces should we test?" Give each proposed one a one-line note on what it catches and what it misses.
- **Run under `implement`**, inline or in a background subagent: don't ask. Use the test interfaces the ticket names, as confirmed in its spec's Testing Decisions. A behavior outside them is tested through a confirmed test interface when one can observe it; what that cannot reach is recorded in the ticket as a deferral for `code-review`. A ticket whose Test interfaces says "None" gets no test. When no confirmed test interface can observe the behavior, or neither the ticket nor its spec lists any test interfaces, stop that ticket: write its progress under its `## Comments`, mark it for a human the way the tracker says, and report it; the round's other tickets go on.

When the shape of that interface is itself in question (how deep the module is, where the seam belongs, what the interface should expose), call the Skill tool with "codebase-design" for the vocabulary. It is the shared source of the module, interface, depth, seam, adapter, leverage and locality terms, and it is a reference to consult, not a session to run.

## Anti-patterns

- **Implementation-coupled**: mocks internal collaborators, tests private methods, or verifies through a side channel (querying the database instead of using the interface). The tell: the test breaks when you refactor but behavior hasn't changed.
- **Tautological**: the assertion recomputes the expected value the way the code does (`expect(add(a, b)).toBe(a + b)`, a snapshot derived by hand the same way, a constant asserted equal to itself), so it passes by construction and can never disagree with the code. Expected values must come from an independent source of truth: a known-good literal, a worked example, the spec.
- **Horizontal slicing**: writing all tests first, then all implementation. Bulk tests verify _imagined_ behavior: you test the _shape_ of things rather than user-facing behavior, the tests go insensitive to real changes, and you commit to test structure before understanding the implementation. Work in **vertical slices** instead: one test → one implementation → repeat, each test a **tracer bullet** that responds to what the last cycle taught you.

## Rules of the loop

- **Red before green.** Write the failing test first, then only enough code to pass it. Don't anticipate future tests or add speculative features.
- **One slice at a time.** One test interface, one test, one minimal implementation per cycle.
- **Refactoring is not part of the loop.** It stays out of the red → green cycle and is split between two roles: the `code-review` skill finds what to refactor; whoever called the review applies it. Under `implement`, that is its "Review and land" step; when `/tdd` runs on its own, it is the agent or user who ran `/code-review`, before the work is called done.
