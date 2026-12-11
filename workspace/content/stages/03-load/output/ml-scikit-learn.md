# Load: ml-scikit-learn
Date: 2026-12-10
Registry id: 5

## Files written
- `portfolio/fixtures/project-ml-scikit-learn.json`: project pk 5 (order 6) plus screenshots 501 and 502, generated from the approved draft. No related project.
- `portfolio/fixtures/skills.json`: rewritten; 35 confirmed skills (new: scikit-learn, pandas, Model training and evaluation).
- `workspace/content/raw/ml-scikit-learn/ml-digits-and-game-ratings.ipynb`: the Colab notebook behind "Run it in Colab" (my two scripts; CSVs load from GitHub; `fmt="d"` on the game ratings heat map).
- `workspace/assistant/knowledge.md` and `knowledge.txt`: Projects section now includes this project; Skills line adds scikit-learn, pandas, and model training and evaluation.

## Images copied
| From `raw/ml-scikit-learn/` | To `static/img/projects/ml-scikit-learn/` | Size |
|---|---|---|
| `game-ratings-confusion-matrix-whole-numbers.png` | `01-cover.png` | 32 KB |
| `digits-samples.png` | `02-digits-samples.png` | 20 KB |
| `digits-confusion-matrix.png` | `03-digits-confusion-matrix.png` | 32 KB |

All drawn by my own code (run unchanged, except `fmt="d"` on the cover). None over 1 MB or 2000px.

## Audit
| Check | Result |
|---|---|
| Valid JSON | PASS: all fixtures load together on a fresh database (49 objects) |
| Ids | PASS: pk 5 = registry id; screenshots 501, 502 |
| Tools | PASS: 4 tools, all confirmed |
| Related | PASS: none |
| Images | PASS: all 3 paths exist under `static/` |
| Text match | PASS: generated from the approved draft with no rewording |
| Line breaks | PASS: 2 paragraphs in `business_problem`; 5 key features |
| Tests | PASS: 54 tests |

## Notes
- The Colab button and GitHub link work only after this commit is pushed (Colab reads the notebook from GitHub).
- Re-upload `knowledge.txt` in Chatbase.
- `jupyter` skill left as a candidate: the notebook is a demo, not how I built the project.
