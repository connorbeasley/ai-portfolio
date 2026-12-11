# Intake: ml-scikit-learn
Status: complete
Registry id: 5
Last updated: 2026-12-10

## Source inventory
| File | What it is | Use for |
|---|---|---|
| `raw/ml-scikit-learn/ml1.py` | My handwritten digits script, copied from `C:\Users\conno\OneDrive\Documents\AI-Course\ml` (the professor's `ml` repo with my work added) | Digits facts, code |
| `raw/ml-scikit-learn/game_ratings.py` | My game ratings script (from `ml\game_ratings\`, the most complete of my two versions) | Game ratings facts, code |
| `raw/ml-scikit-learn/game_ratings_train.csv`, `_test.csv`, `_target_names.csv` | The three data files the professor gave us | Data, numbers |
| `raw/ml-scikit-learn/class-slides-machine-learning-part-1.pdf` | "Machine Learning Part I" slides we followed in class | Original assignment, digits walkthrough |
| `raw/ml-scikit-learn/digits-samples.png`, `digits-confusion-matrix.png`, `game-ratings-confusion-matrix.png` | Charts my scripts draw, saved by running them unchanged on Dec 10 | Screenshots |
| `raw/ml-scikit-learn/ml-digits-and-game-ratings.ipynb` | Both scripts as one notebook for Google Colab (Claude made it Dec 10; same code, except CSVs load from GitHub and the game ratings heat map adds `fmt="d"` for whole numbers, per me). Verified: same results as the scripts | Live demo |
| `raw/ml-scikit-learn/game-ratings-confusion-matrix-whole-numbers.png` | The game ratings heat map from the Colab version (whole numbers) | Cover |
| Chat with me, Dec 10 | Assignment, my part, my answers | Facts, "In my words" |

## Original assignment
In class we followed the "Machine Learning Part I" slides: load scikit-learn's handwritten digits dataset, explore it, split it 75/25 into training and testing sets, train a k-nearest neighbors (KNN) classifier, check its predictions and accuracy, and visualize a confusion matrix as a heat map. The assignment was to create a file that would predict a video game's rating, using three CSV files the professor gave us. (slides, me)

## Facts
- What it is: Two k-nearest neighbors classification models built with scikit-learn. One recognizes handwritten digits (0 to 9) from 8-by-8 pixel images; the other predicts a video game's ESRB rating (Everyone, Everyone 10+, Teen, Mature) from its content descriptors. (scripts)
- Who it's for (real or intended user): Class exercise. The slides frame the digits model around a postal service reading handwritten ZIP codes. (slides)
- Real client or class scenario: Class assignment. (me)
- How it works:
  1. Digits: loads scikit-learn's digits dataset (1,797 images, 64 pixel features each), shows a grid of sample digits with their labels, and splits the data 75/25 (1,347 training, 450 testing) with `train_test_split`. (ml1.py, run output)
  2. Trains `KNeighborsClassifier`, predicts the 450 test images, lists the wrong predictions, prints accuracy, and draws the confusion matrix as a seaborn heat map. (ml1.py)
  3. Game ratings: reads the professor's training (1,895 games) and testing (500 games) CSV files with pandas. Each game has 32 features: the console and 31 yes/no content descriptors such as blood, language, crude humor, and simulated gambling. (game_ratings.py, CSVs)
  4. Drops the title and the rating column to get the features, trains `KNeighborsClassifier`, and predicts each test game's rating. (game_ratings.py)
  5. Turns the rating numbers into names (Everyone, Everyone 10+, Mature, Teen), prints accuracy and the wrong predictions, and draws a confusion matrix heat map. (game_ratings.py)
- Features:
  - Recognizes handwritten digits 0 to 9 from 8-by-8 pixel images (ml1.py)
  - Predicts a game's ESRB rating from 32 features: console plus 31 content descriptors (game_ratings.py)
  - Trains on one set of data and tests on data the model hasn't seen (both scripts)
  - Measures accuracy and lists every wrong prediction (both scripts)
  - Confusion matrix heat maps that show which classes get mixed up (both scripts)
- Tools (skill slugs): python, scikit-learn, pandas, model-evaluation (scripts; me: scikit-learn as its own skill)
- Numbers or evidence (run Dec 10, scripts unchanged):
  - Digits: 97.78% accuracy on 450 test images; 10 wrong. 8s were hardest: 39 of 44 correct. These match the class slides exactly, since the code follows the walkthrough with the same settings (`random_state=11`).
  - Game ratings: 82.00% accuracy on 500 test games. Confusion matrix (rows are actual, columns predicted; order Everyone, Everyone 10+, Mature, Teen): Everyone 97 of 100 correct; Everyone 10+ 106 of 126; Mature 62 of 90 (26 predicted Teen); Teen 145 of 184 (23 predicted Everyone 10+).
- Repo link: none of my own (my `ml` folder is a clone of the professor's repo). The scripts and CSVs are in this portfolio repo at `workspace/content/raw/ml-scikit-learn/`.
- Demo link: Google Colab, opened from the notebook in this repo: https://colab.research.google.com/github/connorbeasley/ai-portfolio/blob/main/workspace/content/raw/ml-scikit-learn/ml-digits-and-game-ratings.ipynb (works once pushed; Runtime > Run all; needs a Google sign-in)
- Solo or team; my part: Solo. My professor helped me understand the project more than AI did; AI only helped explain nuanced questions after the fact. The digits script follows the class walkthrough; the game ratings script applies the same steps to the professor's game data. (me, scripts)
- Date completed (month and year): November 2026 (files dated Nov 10 to 12) (me, file dates)
- Is it still live and working today: Yes, runs locally and in Colab. (Dec 10 run)
- Course label: "Artificial Intelligence: Principles and Applications" (registry decision)
- Title: "Machine Learning: Digits and Game Ratings" (me)

## In my words
(My answers exactly as I gave them. Do not edit.)
- Why this matters to a business: I think a business would care about this because this level of analysis can be applied to other ways of creating a ml model for other large data sets, whether it be for company level data analysis, trading/investing decisions, etc.
- The hardest part: The hardest part was just understanding what the packages we were installing did since we didn't really have time during class to review them.
- How I solved it (or what I'd still fix): Our professor helped us with understanding this project more than AI did. AI really only helped with explaining nuanced questions after the fact
- What I learned: I learned just how important training data is for these models and the influence that bias or incorrectness can have.
- What I'd do differently next time: If I were to do this differently, I would take some more time to myself to read up on the different packages we were installing so that I had a better understanding of what I was doing, while I was doing it (specifically relating to the coding syntax rather than the general structure).

## Screenshots
| Raw file | New name | Shows | Alt text draft |
|---|---|---|---|
| `game-ratings-confusion-matrix-whole-numbers.png` (the Colab version, with `fmt="d"`) | 01-cover.png | Game ratings confusion matrix | Heat map of the game ratings model's predictions: actual ratings down the side, predicted across the top, with most games on the diagonal and Mature games often predicted as Teen |
| `digits-samples.png` | 02-digits-samples.png | 24 sample digit images with labels | A grid of 24 handwritten digit images from scikit-learn's digits dataset, each labeled with the digit it shows |
| `digits-confusion-matrix.png` | 03-digits-confusion-matrix.png | Digits confusion matrix | Heat map of the digits model's predictions for digits 0 to 9, nearly all on the diagonal, with a few 8s predicted as other digits |

## Gaps
- [x] "How I solved it": answered Dec 10.
- [ ] `jupyter` skill stays a candidate: the Colab notebook is a demo I added, not how I built it. Decide at the draft.
