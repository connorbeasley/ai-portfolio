# Load: handyman-agent
Date: 2026-12-10
Registry id: 8

## Files written
- `portfolio/fixtures/project-handyman-agent.json`: project pk 8 (order 3) plus screenshots 801, 802, 803, generated directly from the approved draft. `related_project` is 2 (Job Search Agent) under "How I got here".
- `portfolio/fixtures/project-job-search-agent.json`: regenerated now that Handyman exists. Only change: `related_project` 8 under "What came from this".
- `portfolio/fixtures/skills.json`: regenerated; unchanged (32 confirmed skills).

## Images copied
| From `raw/handyman-agent/` | To `static/img/projects/handyman-agent/` | Size |
|---|---|---|
| `handyman-email.png` | `01-cover.png` | 84 KB, 939x708 |
| `handyman-form.png` | `02-form.png` | 52 KB, 1918x1000 |
| `handyman-canvas.png` | `03-workflow.png` | 112 KB, 1819x495 |
| `handyman-run.png` (browser tabs and address bar cropped) | `04-run.png` | 288 KB, 1918x1008 |

None over 1 MB or wider than 2000px. My personal Gmail address is hidden in the email and form screenshots, in both `raw/` and `static/`.

## Audit
| Check | Result |
|---|---|
| Valid JSON | PASS: all real fixtures load together on a fresh database (43 objects) |
| Ids | PASS: pk 8 = registry id; screenshots 801 to 803; no collisions |
| Tools | PASS: 7 tools, all confirmed skills |
| Related | PASS: Handyman points to 2 ("How I got here"), Job Search points to 8 ("What came from this"); both sections render |
| Images | PASS: all 4 paths exist under `static/` |
| Text match | PASS: fixture text generated from the approved draft with no rewording |
| Line breaks | PASS: 2 paragraphs in `business_problem`; 6 key features |
| Tests | PASS: 52 tests |

## Notes
- Demo link left blank: the Google Form only works while n8n runs on my computer, and submissions would send email from my Gmail. Can be added later in the draft and reloaded.
- The run screenshot still shows the version name "Pleasebethefinalversion"; crop later if wanted.
- Assistant knowledge refresh: skipped, build 10 hasn't run yet.
