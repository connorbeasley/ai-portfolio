# Load: job-search-agent
Date: 2026-12-10
Registry id: 2

## Files written
- `portfolio/fixtures/project-job-search-agent.json`: project pk 2 (order 2) plus screenshots 201 and 202, generated directly from the approved draft. `related_project` is `null` for now: Handyman (id 8) isn't loaded yet. When it loads, this fixture is regenerated so the "What came from this" link appears.
- `portfolio/fixtures/skills.json`: rewritten from all 32 confirmed skills (new: Google Sheets, API integration; Workflow automation confirmed).
- `portfolio/fixtures/project-pickleball-league.json`: regenerated with the new generator; only change is the two empty related fields.

## Images copied
| From `raw/job-search-agent/` | To `static/img/projects/job-search-agent/` | Size |
|---|---|---|
| `job-search-run.png` | `01-cover.png` | 273 KB, 1918x1002 |
| `job-search-canvas.png` | `02-workflow.png` | 209 KB, 1918x1066 |
| `job-search-sheet.png` | `03-sheet.png` | replaced Dec 10 with the screenshot after the Description fix |

## Audit
| Check | Result |
|---|---|
| Valid JSON | PASS: all real fixtures load together on a fresh database (39 objects) |
| Ids | PASS: pk 2 = registry id; screenshots 201, 202 |
| Tools | PASS: 7 tools, all confirmed skills |
| Related | PASS: `null` because Handyman's fixture doesn't exist yet |
| Images | PASS: all 3 paths exist under `static/` |
| Text match | PASS: fixture text matches the approved draft exactly |
| Line breaks | PASS: 2 paragraphs in `business_problem`; 6 key features |
| Tests | PASS: 52 tests |

## Notes
- Raw workflow JSON in the repo has the Google Sheet ID redacted; it never contained API keys (n8n keeps credentials out of exports).
- The sheet screenshot was replaced with the version after the Description fix.
- Assistant knowledge refresh: skipped, build 10 hasn't run yet.
