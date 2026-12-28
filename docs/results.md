# Findings and limitations

## A simple start and an uncertain roadmap

If the product had stopped with support for skipped tests, B would have 39 nonblank lines and four classes versus nine lines and no classes in A and C. Its extra format slot would still have one implementation. These counts include imports and registration. They do not measure complexity as experienced by a reader.

At R2, B adds a JSON class, import and registration in two files. No old function changes. C pays for moving from a direct function to an immutable result, separate policy and two formatters. Git shows 49 additions and eight deletions for C versus 11 additions for B. One-time reorganization includes blank lines, imports and layout. The experiment does not measure the time spent designing or reviewing it.

R3 changes one existing function in each variant. In B and C only can_release changes. In A the same function also handles output. When R4 arrives, A extends that function by two lines. B adds a method and wires a renderer. C adds a function and an entry in FORMATS. Zero changed old functions still involves new production code.

## Which principle does each observation illuminate?

| Question | Evidence |
|---|---|
| SRP | The release rule moves independently of presentation at R3. |
| OCP | Compare the existing symbol changes for JSON and Markdown. The extension point protects one axis only. |
| LSP | A matching render signature still permits reporting EMPTY as PASS. |
| ISP | TextOnly needs one operation. It can participate without upload, file or registration methods. |
| DIP | B's core owns the protocol. Concrete renderers depend on the result contract. C's build accepts a callable. Neither core imports the formats. |
| DRY | One source of counts per design. A passing run and a permitted release answer different questions. |
| KISS | A remains a plausible choice for a small closed set of outputs. Counting lines cannot establish comprehension. |
| YAGNI | Stopping at R1 versus continuing to R4 changes the value of B's early extension mechanism. |

## Two faulty clients

There are 455 triples of passed, failed and skipped counts with total at most twelve, including zero. 91 triples have no failures. Of these, 13 have no executed tests and six qualify for release. The other 72 pass but are held. One client ships on PASS alone, the other mistakes a blocked nonempty run for FAIL. Each makes 72 errors per design on exactly the same triples. The CSV records each affected triple once per design, giving 216 rows. These are counts of constructed inputs, not production rates.

![Passing runs without release shown in gold, release in green, empty in grey](../results/decisions.png)

## Substitution

The text contract requires the exact status and counts. TextOnly implements just render. B receives an instance in a fresh service, C receives its bound method. A has no public extension mechanism and is excluded from this probe. Both substitutions pass all 455 cases in each compatible design. FalseGreen reuses the same signature but reports PASS whenever no tests fail. It fails on precisely the empty run and all twelve skip-only counts per design. The release decision remains correct in all 1,820 substitution calls because it uses the original summary. These checks cover one contract, not all valid implementations.

## Limits

The [protocol](protocol.md) was written before R0. This is a scripted history and future changes were known. All three approaches use the same domain and developer. There was no randomized trial, production traffic or measurement of maintenance time. More formats, different data requirements or externally maintained plugins might change the trade-offs. The [companion article](https://werzingerma.github.io/#/software-architecture/1/4) links the source texts and distinguishes this demonstration from research on reader comprehension.
