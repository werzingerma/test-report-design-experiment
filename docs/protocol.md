# Plan recorded before R0

A fictional CI service reports results and decides whether to release. Compare three implementations of the same public Python function, `report(events, fmt="text") -> (str, bool)`. Input is a tuple of event codes, one per test. Supported formats return a deterministic report plus a release decision. Unsupported names raise ValueError. Valid event codes depend on the release. No file, network, retries or test runner.

**A · Direct.** Keep one function and a branch for each format. Share the calculation across the branches. **B · Early extension.** Start with a renderer contract, registry, service and result type. **C · Incremental.** Start as A. Extract a result and renderer functions when a second format arrives. Do not equate any design with SOLID itself.

| Tag | Requirement added to the previous version |
|---|---|
| R0 | Text. Count P and F. Any F means FAIL. At least one P and no F means PASS. No execution means EMPTY. Release iff PASS. |
| R1 | Accept S (skipped). Display its count. A run with only skips is EMPTY. |
| R2 | Add JSON. Preserve text and release behavior. |
| R3 | Release only on PASS with at least ten executed tests. Status is unchanged. |
| R4 | Add Markdown. Preserve every previous output. |

Text is `STATUS p=P f=F` with ` s=S` from R1 (uppercase placeholders denote counts). JSON fields are status, passed, failed and skipped. Markdown wraps just the status in double asterisks and keeps the text counts. For each stage check all count vectors with at most twelve events in canonical order, and a separate reversed-order regression check. All thresholds are illustrative, not deployment guidance.

## Questions and predictions

1. Does a registry require more initial source than a direct function? Measure nonblank production lines, functions and classes using the same formatter and AST. Counts describe structure, not ease of comprehension.
2. Which existing function bodies must change for the second and third formats? Compare syntax trees excluding locations and count additions and deletions via Git. Count wiring and new functions separately. Expect B to protect the calculation earlier and C to need extraction at R2.
3. When status and release diverge, compare two intentionally faulty one-rule solutions against the contract. Count affected input vectors and show the smallest examples.
4. Substitute a renderer that silently calls empty results successful. Can it pass ordinary cases? Compare all vectors against the specified text. Check that the release result remains independent.
5. Supply a formatter that can only render, with no registration or output-device methods. See where it can be used without editing production code. Inspect dependency direction, too.
6. Compare stopping at R1 versus carrying on to R4. These are prefixes of one synthetic roadmap. We know the full plan upfront. This is neither a blind prediction exercise nor a controlled study of developer time.

Each release is a real commit based on the previous release. Analysis, tests and CLI are outside the measured packages. The exercise isolates examples and counterexamples, not causal effects of individual principles.
