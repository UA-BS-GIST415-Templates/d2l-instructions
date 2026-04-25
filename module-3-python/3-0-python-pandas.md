# Instructions for Assignment 3-0: Python Programming with Pandas

## Overview

`pandas` is the foundational Python library for working with tabular data — think of it as a programmable version of Excel or a QGIS attribute table. Because the spatial library `geopandas` (used in the next assignment) is built directly on top of pandas, mastering pandas first makes everything that follows much easier. In this assignment you will work through five pandas lessons using a real U.S. baby names dataset, then submit screenshots documenting your progress.

**You will:**
- Install Anaconda and create a `geo37` conda environment
- Launch Spyder (the Python IDE bundled with Anaconda)
- Work through 5 pandas lessons covering loading, filtering, grouping, indexing, and merging data
- Capture screenshots of your Spyder workspace at each milestone
- Submit via Pull Request

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Install Anaconda and Set Up Your Environment

If not already done from Assignment 0-1:

1. Download Anaconda (Python 3.x, 64-bit) from [anaconda.com/download](https://www.anaconda.com/download)
2. Install it (accept all defaults)
3. Open **Anaconda Navigator**
4. Go to the **Environments** tab → click **Create**
5. Name the environment: `geo37`
6. Select Python 3.x
7. Click **Create**
8. In the `geo37` environment, search for and install: `pandas`, `matplotlib`

### 3] Launch Spyder

1. In Anaconda Navigator, make sure **`geo37`** is selected in the environment dropdown
2. Click **Home** tab
3. Click **Launch** under **Spyder**

Spyder opens with three panels:
- **Left:** Code editor (where you write your script)
- **Top right:** Variable Explorer (where you inspect DataFrames)
- **Bottom right:** IPython Console (where output appears)

> **Common mistake:** Always launch Spyder from the `geo37` environment in Navigator, not from the system Start menu. If you launch from the wrong environment, pandas may not be installed.

### 4] Complete All Five Lessons

Work through each lesson at the links below. Type the code in Spyder's editor, run it, and inspect results in the Variable Explorer. Save all your code to a file named `lessons.py`.

> **Critical note:** The lessons were written for Jupyter Notebooks and include the line `%matplotlib inline`. **Do NOT include this line in Spyder** — it will cause a syntax error. Simply skip that line whenever you see it. Plots will open in a separate window automatically.

**Lesson 1 — Loading Data and Basic Exploration**
[nbviewer.org/urls/bitbucket.org/hrojas/learn-pandas/raw/master/lessons/01%20-%20Lesson.ipynb](https://nbviewer.org/urls/bitbucket.org/hrojas/learn-pandas/raw/master/lessons/01%20-%20Lesson.ipynb)

Skills: `pd.read_csv()`, `.head()`, `.tail()`, `.sort_values()`, `.plot()`

**Screenshot `lesson1.png`:** After completing the lesson, take a full screenshot of your Spyder desktop showing the bar graph of the most popular name.

**Lesson 2 — Filtering and Sorting**
[nbviewer.org/urls/bitbucket.org/hrojas/learn-pandas/raw/master/lessons/02%20-%20Lesson.ipynb](https://nbviewer.org/urls/bitbucket.org/hrojas/learn-pandas/raw/master/lessons/02%20-%20Lesson.ipynb)

Skills: Boolean indexing (`df[df['year'] == 2000]`), chaining conditions, sorting filtered results

**Screenshot `lesson2.png`:** After completing the lesson, take a screenshot showing the sorted table and graph.

**Lesson 3 — Grouping and Aggregation**
[nbviewer.org/urls/bitbucket.org/hrojas/learn-pandas/raw/master/lessons/03%20-%20Lesson.ipynb](https://nbviewer.org/urls/bitbucket.org/hrojas/learn-pandas/raw/master/lessons/03%20-%20Lesson.ipynb)

Skills: `.groupby()`, `.sum()`, `.mean()`, multi-line subplots

**Screenshot `lesson3.png`:** After completing the lesson, take a screenshot showing the figure with all four state lines plotted.

**Lesson 4 — Multi-Index and Advanced Selection**
[nbviewer.org/urls/bitbucket.org/hrojas/learn-pandas/raw/master/lessons/04%20-%20Lesson.ipynb](https://nbviewer.org/urls/bitbucket.org/hrojas/learn-pandas/raw/master/lessons/04%20-%20Lesson.ipynb)

Skills: `.set_index()`, `.loc[]` for label-based selection, hierarchical data

**Screenshot `lesson4.png`:** After completing the lesson, take a screenshot showing the last 5 records of the DataFrame.

**Lesson 5 — Merging DataFrames**
[nbviewer.org/urls/bitbucket.org/hrojas/learn-pandas/raw/master/lessons/05%20-%20Lesson.ipynb](https://nbviewer.org/urls/bitbucket.org/hrojas/learn-pandas/raw/master/lessons/05%20-%20Lesson.ipynb)

Skills: `.merge()` to join two DataFrames — the pandas equivalent of a SQL or QGIS table join

**Screenshot `lesson5.png`:** After completing the lesson, take a screenshot showing the final merged DataFrame printed without the row index.

### 5] Submit via Pull Request

1. Create a branch named `pandas`
2. Add all five screenshots to the repository
3. Commit with message: `Add pandas lesson screenshots`
4. Open a Pull Request from `pandas` → `main`

---

## Final Checklist

- [ ] `lesson1.png` — Spyder desktop with bar graph of most popular name **(8 points)**
- [ ] `lesson2.png` — Spyder desktop with sorted table and graph **(8 points)**
- [ ] `lesson3.png` — Spyder desktop with multi-state subplot **(8 points)**
- [ ] `lesson4.png` — Spyder desktop with last 5 DataFrame rows visible **(8 points)**
- [ ] `lesson5.png` — Spyder desktop with merged DataFrame (no row index) **(8 points)**

**Total: 40 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md  ← assignment reference
    └── LICENSE    ← MIT license
```

**Files you create/modify on your `pandas` branch:**

```
    ├── lesson1.png  ← Spyder with bar graph of most popular name
    ├── lesson2.png  ← Spyder with sorted table and graph
    ├── lesson3.png  ← Spyder with multi-state subplot
    ├── lesson4.png  ← Spyder with last 5 DataFrame rows
    └── lesson5.png  ← Spyder with merged DataFrame (no row index)
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
