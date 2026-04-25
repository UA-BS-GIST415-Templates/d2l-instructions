# Instructions for Assignment 1-0: GitHub Branching Workflow

## Overview

Branching is the feature that makes GitHub useful for real collaborative projects. Instead of editing files directly on the main branch (where mistakes can break everyone's work), you create a separate branch, make your changes safely, and then propose merging them back through a Pull Request. This is how every open source GIS project — QGIS, PostGIS, Leaflet — manages contributions from hundreds of developers. This assignment gives you hands-on practice with that workflow.

**You will:**
- Read the official GitHub branching documentation
- Create a branch in your assignment repository
- Edit a file and commit your changes
- Open a Pull Request for review

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Read the Documentation

Read the following two short pages before starting. They explain the concepts you are about to practice:

- **About branches:** [docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-branches](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-branches)
- **Creating and deleting branches:** [docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-and-deleting-branches-within-your-repository](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-and-deleting-branches-within-your-repository)

### 3] Create a Branch Named `assignment`

In your repository on GitHub.com:
1. Click the branch dropdown (shows **main** or **master**)
2. Type `assignment` in the text box
3. Click **Create branch: assignment**

All your edits for this assignment go on the `assignment` branch.

### 4] Edit the README on the `assignment` Branch

With the `assignment` branch selected:
1. Click `README.md`
2. Click the pencil icon to edit
3. Answer the following questions by adding your responses below each one in the file:

   **Q1:** What problem does branching solve? Describe a scenario where editing directly on the main branch could cause problems for a team.

   **Q2:** What is the difference between a `commit` and a `push`?

   **Q3:** You are working on a bug fix. Describe the full workflow from creating a branch to getting your fix into the main branch.

   **Q4:** What is a "merge conflict" and when does it happen?

4. Scroll down, write a commit message like `Answer branching questions`, and commit to the `assignment` branch

### 5] Open a Pull Request

1. Click the **Pull requests** tab
2. Click **New pull request**
3. Set **base:** `main` and **compare:** `assignment`
4. Click **Create pull request**
5. Write a 1–2 sentence description
6. Click **Create pull request**

Do **not** merge — leave it open for the instructor.

---

## Final Checklist

- [ ] Branch named `assignment` created in the repository **(5 points)**
- [ ] `README.md` updated with answers to all 4 questions on the `assignment` branch **(12 points)**
- [ ] Pull Request open from `assignment` → `main` with a description **(3 points)**

**Total: 20 Points**

---


---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md                    ← answer the questions in this file
    ├── LICENSE                      ← MIT license
    └── .github/workflows/check.yml  ← auto-checks your submission
```

**Files you create/modify on your `assignment` branch:**

```
    └── README.md  ← edited with answers to Q1–Q4
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
