# Python: From "Hello World" to "Why Is My Model Overfitting"

Every Python thing I've ever touched lives here: basics, OOP, advanced stuff, ML, a bit of OpenCV and Deep Learning.
I made this repo to learn Python. **PLEASEEEEE DON'T JUDGE MEEE!!!!!!!**
(And if you still judge me, you are a bad person. It's in writing now.)

The folders are numbered in the order I learned things, so if you're following along, start at `01` and work your way down.

## What's in here

| # | Folder | What you'll find |
|---|--------|------------------|
| 01 | [`01_Python_Basics`](01_Python_Basics) | I/O, operators, strings, tuples, sets, dictionaries, functions, scopes, error handling, file handling, standard libraries. Practice questions in `Questions/`, small scripts in `scripts/` |
| 02 | [`02_OOP`](02_OOP) | Classes & objects, encapsulation, inheritance, polymorphism, abstraction |
| 03 | [`03_Advanced_Python`](03_Advanced_Python) | Decorators, context managers, iterators & generators, regex, multithreading, multiprocessing |
| 04 | [`04_Machine_Learning`](04_Machine_Learning) | The ML journey, step by step (see below) |
| 05 | [`05_Deep_Learning`](05_Deep_Learning) | Perceptron → ANN → CNN → RNN / LSTM |
| 06 | [`06_Computer_Vision`](06_Computer_Vision) | OpenCV experiments: trackbars & colour channels, blur detection, RTSP stream viewer, dataset relabelling |
| 07 | [`07_Mini_Projects`](07_Mini_Projects) | A Snakes & Ladders game (Tkinter) and a self-restarting script |
| — | [`Tests_and_Practice`](Tests_and_Practice) | Me getting tested. Results classified |
| — | [`data`](data) | The datasets, images and videos the notebooks chew on |

### Inside `04_Machine_Learning`

| Folder | Topic |
|--------|-------|
| `01_NumPy` | Arrays, linear algebra, practice questions |
| `02_Pandas` | DataFrames, datetime, Airbnb analysis |
| `03_Matplotlib` | Plotting basics |
| `04_EDA` | Exploratory data analysis & preprocessing |
| `05_Regression` | Linear regression, decision trees, random forests, tuning; `On_Datasets/` applies them to real datasets |
| `06_Classification` | Logistic regression; `On_Datasets/` has LTFS, stellar, travel insurance, video game sales |
| `07_Clustering` | Clustering basics; `On_Datasets/` has Facebook Live, passenger satisfaction, AI index, credit cards |
| `08_Audio_Language_ID` | Building manifests for a spoken-language-identification dataset |

## How to run this thing
1. Clone it.
2. `pip install -r requirements.txt`. I might have forgotten some libraries. SORRY!!!
3. Open any notebook and run it. Paths to files in `data/` are relative to the notebook, so they should just work as long as you start Jupyter from inside the repo.
4. Some notebooks use files that are too big for GitHub or lived on my laptop (`flights.csv`, the digit-recognizer `train.csv`, the fight-detection image set, and a few CSVs from my Downloads folder). Those cells will break unless you grab the data yourself. I already warned you. If it still breaks after that, there's something seriously wrong with *you*.
5. If I forgot anything else, let me know. THANK YOU!!!

**Enjoy!!!!!!!!!!!!!!!!!!!**

Sibling repo, for when you want more pixels: [OpenCV](https://github.com/SachitPandya/OpenCV)

*Sachit Pandya*
