# Load: pickleball-league
Date: 2026-12-10
Registry id: 7

## Files written
- `portfolio/fixtures/project-pickleball-league.json`: project pk 7 plus screenshots 701, 702, 703. Generated directly from the approved draft, so the text is not retyped.
- `portfolio/fixtures/skills.json`: rewritten from all 29 `confirmed` rows in the skills registry, including the new `note` column (only Chatbase has a note).

## Images copied
| From `raw/pickleball-league/` | To `static/img/projects/pickleball-league/` | Size |
|---|---|---|
| `image.png` | `01-cover.png` | 176 KB, 1917x1066 |
| `image copy.png` | `02-standings.png` | 123 KB, 1909x1057 |
| `image copy 2.png` | `03-scramble-rounds.png` | 145 KB, 1918x1075 |
| `image copy 3.png` | `04-director-tools.png` | 91 KB, 1918x1012 |

None are over 1 MB or wider than 2000px.

## Audit
| Check | Result |
|---|---|
| Valid JSON | PASS: on a fresh database, `skills.json` and every `project-*.json` loaded in one `loaddata` call (33 objects) |
| Ids | PASS: project pk 7 = registry id; screenshots 701 to 703; no collisions (sample data uses 900s and also loads alongside) |
| Tools | PASS: all 8 draft slugs map to confirmed skills (pks 10, 20, 4, 42, 46, 11, 32, 31) |
| Images | PASS: the cover and all 3 screenshot paths exist under `static/` |
| Text match | PASS: every text field matches the draft exactly |
| Line breaks | PASS: `business_problem` has 2 paragraphs split by a blank line; `key_features` has 6 lines |
| Tests | PASS: 12 tests |

## Not done yet, and why
- **Comparing the detail page against the draft:** the project detail page doesn't exist until build 04. Check it then.
- **Assistant knowledge refresh:** `workspace/assistant/knowledge.md` doesn't exist yet (build 10 runs later). Build 10 will include this project.

## For build 04
- Tool chips: models.md orders skills by category (alphabetical), then order. On this page that shows AI tool and concept chips before Django and Python, though the draft lists Django and Python first. Decide in build 04 whether chips follow the draft order or a fixed category order.

## Update Dec 10
- Added the `claude` skill to the tools (I used Claude on this project as well as Claude Code). Fixture regenerated; all fixtures load on a fresh database; 52 tests pass.
