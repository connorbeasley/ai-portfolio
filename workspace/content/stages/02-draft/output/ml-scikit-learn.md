# Draft: ml-scikit-learn
Status: approved
Registry id: 5

## title
Machine Learning: Digits and Game Ratings

## course_label
Artificial Intelligence: Principles and Applications

## summary
Two scikit-learn models that recognize handwritten digits and predict a video game's ESRB rating from its content, each tested on data it hadn't seen.

## business_problem
Sorting things into categories by hand is slow when there are thousands of them, like the handwritten ZIP codes a postal service has to read on every letter. A classification model learns from examples that are already labeled, then sorts new ones on its own.

These two class models show the full process on two datasets: train on one part of the data, test on the rest, and check exactly where the model goes wrong. The same steps apply to other large data sets, from company-level data analysis to trading and investing decisions.

## tools
scikit-learn, pandas, python, model-evaluation

## key_features
Recognizes handwritten digits 0 to 9 from 8-by-8 pixel images
Predicts a game's ESRB rating from its console and 31 content descriptors, like blood or crude humor
Trains on one set of data and tests on data the model hasn't seen
Measures accuracy and lists every wrong prediction
Confusion matrix heat maps that show which ratings or digits get mixed up

## role
I built both models solo in Python for class. My professor helped me understand the project most; I used AI afterward to explain more nuanced questions. The digits model follows the class walkthrough step by step. For the assignment, I applied the same steps to the professor's video game data: I loaded the CSV files with pandas, trained the model, turned the rating numbers into names, and charted where it went wrong.

## challenge
The hardest part was understanding what the packages we installed actually did, since we didn't have much class time to review them. The game ratings model also showed a challenge of its own: it got 82% of the 500 test games right, but it often mixed up neighboring ratings, like predicting Teen for 26 of 90 Mature games. My professor helped me understand it, and afterward I used AI to explain the more nuanced questions.

## lessons_learned
I learned how important training data is for these models, and how much bias or mistakes in that data can influence the results. Next time I would take more time on my own to read up on the packages we installed, especially their coding syntax, so I understand what I'm doing while I'm doing it.

## image
img/projects/ml-scikit-learn/01-cover.png

## image_alt
Heat map of the game ratings model's predictions: actual ratings down the side, predicted across the top, with most games on the diagonal and Mature games often predicted as Teen

## screenshots
| order | image | alt_text | caption |
|---|---|---|---|
| 1 | img/projects/ml-scikit-learn/02-digits-samples.png | A grid of 24 handwritten digit images from scikit-learn's digits dataset, each labeled with the digit it shows | Exploring the data first: 24 sample digits, each with the label the model learns from. |
| 2 | img/projects/ml-scikit-learn/03-digits-confusion-matrix.png | Heat map of the digits model's predictions for digits 0 to 9, nearly all on the diagonal, with a few 8s predicted as other digits | The digits model got 97.78% of 450 test images right. 8s were the hardest, with 39 of 44 correct. |

## github_url
https://github.com/connorbeasley/ai-portfolio/tree/main/workspace/content/raw/ml-scikit-learn

## demo_url
https://colab.research.google.com/github/connorbeasley/ai-portfolio/blob/main/workspace/content/raw/ml-scikit-learn/ml-digits-and-game-ratings.ipynb

## demo_label
Run it in Colab

## demo_note
Opens both models in Google Colab. Choose Runtime > Run all; results appear in under a minute. Needs a Google sign-in.

## date_completed
2026-11-01

## Interview prep
### 30-second pitch
In class I learned the standard machine learning process with scikit-learn: load the data, split it into training and testing sets, train a k-nearest neighbors model, and check where it goes wrong. We practiced on handwritten digits and got 97.78% accuracy. Then I applied the same steps to predict video game ratings from content descriptors like blood or crude humor, and got 82% on 500 games it had never seen. I can run both live in Colab.

### Likely questions
| Question | Answer notes (bullets, my facts only) |
|---|---|
| How much did AI do? | Solo. My professor helped me understand the project more than AI did; AI only explained nuanced questions after the fact. The digits script follows the class walkthrough. |
| How does k-nearest neighbors work? | It looks at the training examples closest to a new sample and predicts the most common label among them. scikit-learn's default is 5 neighbors. |
| Why test on separate data? | To measure the model on data it hasn't seen. `train_test_split` holds out 25% by default; the game data came already split (1,895 train, 500 test). |
| What does the confusion matrix show? | Rows are actual ratings, columns are predictions; the diagonal is correct. Mature games were most often predicted as Teen (26 of 90). |
| Why would a business care? | The same process applies to other large data sets: company-level data analysis, trading and investing decisions. |
| What would you change? | Read up on the packages first, especially their syntax, to understand each line while writing it. |
| What did you learn? | Training data matters most; bias or mistakes in it carry straight into the results. |

### Things to show live
- Click "Run it in Colab", then Runtime > Run all: both accuracies and both heat maps appear.
- Walk through the game ratings code: load CSVs, drop title and rating, fit, predict, score, confusion matrix.

### Weak spots to be ready for
- The digits results match the class slides exactly because that part was the class walkthrough; the game ratings model is the assignment.
- My original `game_ratings.py` heat map shows "1.1e+02" and "1.4e+02" (106 and 145), seaborn's default number format. The Colab copy and the cover image add `fmt="d"` so they show whole numbers; be ready to say that one argument is the only difference.
- 82% is lower than the digits model; be ready to say why (a likely reason: neighboring ratings like Teen and Mature can share many of the same content descriptors; check the data before saying it).
- Colab needs a Google sign-in and internet. Open it and sign in before the interview.
- The `diabetes.py` exercise in my class folder is unfinished; it isn't on the site.
