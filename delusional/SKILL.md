---
name: delusional
description: Rewrite a prompt to aim 10x–100x higher before running it. Names the tame ceiling the prompt settles for, the order-of-magnitude lever, the hard invariant that keeps the bold version honest, and the proof bar that shows it worked. Use when the user says "make it delusional", "aim higher", "10x this prompt", or asks to sharpen a prompt before handing it to an agent.
disable-model-invocation: true
---

# Delusional

Your prompts should feel a little delusional. "Make this faster" gets a 10% win. "Make this 100x faster" forces a different design. This skill rewrites a prompt so it asks for the big version, with a guardrail and a proof bar so the agent can't fake it.

Inspired by [@poteto](https://x.com/poteto/status/2126754224843473374):

- make this 100x faster
- delete half the codebase without breaking anything
- turn every bug we've ever fixed into a property test
- find all implicit invariants, formally prove them or find counterexamples

## Input

The prompt to rewrite: the user's argument, or the last prompt they wrote. If there's none, ask for it and stop.

Read enough of the repo or context to make the numbers real (current latency, line count, test count, bug history). Don't guess a baseline you can measure in a minute.

## Lay out four things first

Write these as a short numbered list before the rewrite. One or two sentences each.

1. **The tame ceiling.** The modest, local-minimum improvement the current prompt is implicitly settling for. Say what the agent would most likely deliver if you ran it as written.
2. **The order-of-magnitude lever.** How to push the same axis 10x–100x. Pick one:
   - **Quantitative leap**: 100x faster, 10x smaller, 1,000 cases instead of 10.
   - **Radical subtraction**: delete half of it, one file instead of twelve, zero dependencies.
   - **Total systematization**: every bug ever fixed becomes a test, every screen gets the same audit, every call site migrates.
   - **Exhaustive proof or counterexample**: find all the invariants, prove each one or break it.
   Name the number. "Much faster" is not a lever.
3. **The hard invariant.** The non-negotiable guardrail that stops the aggressive target from cutting corners or breaking behavior. Examples: the public API doesn't change, every existing test still passes, output is byte-identical on the fixture set, no feature is removed.
4. **The proof bar.** The objective check that shows success: a benchmark with before and after numbers, a test suite, a diff metric (lines deleted, deps removed), or a proof or counterexample per invariant. It must be something the agent can run and paste, not a feeling.

## Then rewrite the prompt

Write the new prompt in a fenced block so it's easy to copy. It must:

- Open with the delusional target, stated as a number or an "every/all/zero".
- State the hard invariant as a rule the agent may not break to hit the target.
- State the proof bar as the definition of done, and ask the agent to report it with real numbers.
- Tell the agent that if the full target is impossible, it should get as far as it can, show the measured result, and say exactly what blocks the rest. Falling short with evidence is fine. Hiding it is not.
- Keep every concrete detail from the original prompt (files, names, constraints). Don't drop scope to make room for ambition.

## Stop

Don't run the rewritten prompt. Show the four points and the rewrite, then stop so the user can review, edit and run it themselves.

## Example

Original: "speed up the search endpoint"

1. **Tame ceiling**: add an index or a cache and shave 20–30% off p50.
2. **Lever**: quantitative leap. p95 from 800 ms to under 8 ms, which means no database round trip on the hot path.
3. **Hard invariant**: results are identical, same order, for every query in the fixture set. No stale results older than 1 s.
4. **Proof bar**: a benchmark script run before and after, with p50, p95 and p99 over 10,000 queries, plus the fixture diff showing zero changes.

```
Make the search endpoint 100x faster: p95 from ~800 ms to under 8 ms.

You may not change results: for every query in fixtures/search/*.json the
output must be identical, in the same order. Results may never be more than
1 s stale.

Done means: a benchmark run before and after (10,000 queries, p50/p95/p99)
pasted in your reply, and the fixture diff showing zero changes.

If 100x isn't reachable, get as close as you can, report the measured
numbers, and name exactly what blocks the rest.
```