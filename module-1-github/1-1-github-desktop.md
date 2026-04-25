# Instructions for Assignment 1-1: GitHub Desktop

## Overview

GitHub Desktop is a graphical application that brings the Git workflow — cloning, committing, pushing, and creating Pull Requests — out of the terminal and into a visual interface. While professional developers often use the command line, GitHub Desktop makes it much easier to see what has changed, manage branches, and avoid mistakes. This assignment walks you through using GitHub Desktop to clone your repository, make changes locally, and push them back to GitHub.

**You will:**
- Install and configure GitHub Desktop
- Clone your assignment repository to your computer
- Create a branch and make edits locally
- Commit and push your changes
- Open a Pull Request from GitHub Desktop

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Install and Set Up GitHub Desktop

If you have not already installed GitHub Desktop from Assignment 0-1:

1. Download from [desktop.github.com](https://desktop.github.com/)
2. Install and open it
3. Click **Sign in to GitHub.com** and log in with your GitHub account
4. Configure your name and email when prompted (use your UA email)

### 3] Clone Your Repository

1. In GitHub Desktop, click **File** → **Clone Repository**
2. Click the **GitHub.com** tab — your repositories will appear
3. Find your assignment repository (it will be named something like `1-1-github-desktop-YOUR_USERNAME`)
4. Choose a local path on your computer where you want to store it (e.g., `Documents/GIST415/`)
5. Click **Clone**

The repository is now downloaded to your computer. You can see the files in the **Repository** view.

### 4] Create a Branch Named `desktop`

In GitHub Desktop:
1. Click the **Current Branch** dropdown at the top
2. Click **New Branch**
3. Name it `desktop`
4. Click **Create Branch**

### 5] Edit the README Locally

1. Click **Open in [your editor]** or navigate to the folder in File Explorer/Finder
2. Open `README.md` in any text editor (Notepad, TextEdit, VS Code, etc.)
3. Add your answers to the following questions at the bottom of the file:

   **Q1:** What is the difference between a local repository (on your computer) and a remote repository (on GitHub.com)?

   **Q2:** Explain what `clone`, `commit`, `push`, and `pull` mean in your own words.

   **Q3:** When would you use GitHub Desktop instead of editing files directly on GitHub.com?

   **Q4:** Take a screenshot of your GitHub Desktop interface showing your `desktop` branch and at least one file change visible in the "Changes" panel. Save it as `screenshot-desktop.png` in the repository folder.

4. Save `README.md`

### 6] Commit Your Changes

In GitHub Desktop:
1. You will see `README.md` (and `screenshot-desktop.png`) listed under **Changes**
2. Check both files are checked
3. Write a commit message in the **Summary** box: `Answer GitHub Desktop questions`
4. Click **Commit to desktop**

### 7] Push and Open a Pull Request

1. Click **Publish branch** (or **Push origin** if you have pushed before)
2. Click **Create Pull Request** — GitHub Desktop will open your browser
3. Confirm **base:** `main` and **compare:** `desktop`
4. Add a description and click **Create pull request**

Do **not** merge — leave it open for the instructor.

---

## Final Checklist

- [ ] Repository cloned to your local computer using GitHub Desktop **(4 points)**
- [ ] Branch named `desktop` created **(3 points)**
- [ ] `README.md` updated with answers to all 4 questions **(9 points)**
- [ ] `screenshot-desktop.png` added showing GitHub Desktop with changes panel **(2 points)**
- [ ] Pull Request open from `desktop` → `main` **(2 points)**

**Total: 20 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md                      ← answer the questions in this file
    ├── clone_button.png               ← reference screenshot — how to clone
    └── desktop_opten_this_folder.png  ← reference screenshot — open folder
```

**Files you create/modify on your `desktop` branch:**

```
    ├── README.md               ← edited with answers to Q1–Q3
    └── screenshot-desktop.png  ← GitHub Desktop with changes panel visible
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
