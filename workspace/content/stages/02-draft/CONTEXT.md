# Content 02: Draft

Turn one project's intake file into the exact text for its detail page, plus interview prep notes that never go on the site.

## Inputs

| Source | File/Location | Section/Scope | Why |
|---|---|---|---|
| Previous stage | `../01-intake/output/<slug>.md` | Full file (must say `Status: complete`) | The only source of facts |
| Config | `../../../_config/voice-rules.md` | Full file | How every word must read |
| Reference | `references/field-guide.md` | Full file | What each field must do, length, examples |
| Reference | `references/draft-format.md` | Full file | Output template |
| Registry | `../../project-registry.md` | This project's row | category, accent, header style, related project, featured |

## Process

1. If the intake isn't `Status: complete`, stop and list its open gaps.
2. Draft each field in the order of `draft-format.md`, following `field-guide.md`.
3. Challenge, role, and lessons start from my "In my words" answers. Tighten and fix grammar, keep my meaning and my specifics.
4. Write the Interview prep section: likely questions with short answer notes drawn only from the intake.
5. Run the audit. Revise until it passes.
6. Checkpoint: show me the full draft. I edit the file directly or tell you what to change.
7. Save. Stop.

## Audit

| Check | Pass condition |
|---|---|
| Traceable | Every fact in the draft appears in the intake file |
| Voice | No em dashes, no banned words, no stacked transitions (search for each) |
| Summary | One sentence, 25 words or fewer, says what it is and who it helps |
| Business problem | Names who has the problem and what it costs them (time, money, mistakes) |
| Lengths | Each long field is 2 to 5 sentences; features are 3 to 6 lines |
| Honest framing | Class scenarios aren't presented as real clients; no unproven claims |
| Alt text | Every screenshot has specific alt text (what it shows, not "screenshot") |
| Interview prep | At least 5 questions, including "How much did AI do?" and "What would you change?" |

## Outputs

| Artifact | Location | Format |
|---|---|---|
| Draft | `output/<slug>.md` | Template in `references/draft-format.md` |

The draft is my edit surface. Stage 03 loads exactly what's in it, so my edits are final.
