# Instructions for Assignment 0-1: Class Survey & Software Setup

## Overview

This assignment ensures you have all required accounts created and software installed before the course's technical modules begin. You will complete a survey file in your GitHub repository by filling in your account usernames, system information, and confirming each piece of software is installed and working. Getting this done early prevents delays later in the semester.

**You will:**
- Create GitHub and Docker Hub accounts
- Install QGIS, Docker Desktop, Anaconda, and GitHub Desktop
- Edit a survey file in your GitHub repository with your setup information
- Submit a Pull Request

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L. GitHub will create your personal copy of the repository. Open it in your browser.

### 2] Create Required Accounts

Create the following accounts if you do not already have them. You will need both throughout the course.

**GitHub** (used for all assignment submissions):
- Go to [github.com/join](https://github.com/join)
- Use your UA email address if possible

**Docker Hub** (used in Module 4 for publishing Docker images):
- Go to [hub.docker.com/signup](https://hub.docker.com/signup/)

Write down your usernames — you will enter them in the survey file.

### 3] Install Required Software

Install all four applications before moving on. Specific notes are listed for each.

**GitHub Desktop**
- Download: [desktop.github.com](https://desktop.github.com/)
- Used in Module 1 for cloning repositories and managing branches locally

**Docker Desktop**
- Download: [docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop)
- **Windows users:** Requires Windows 10/11 with WSL 2 enabled. Run `wsl --install` in PowerShell as Administrator if needed, then restart before installing Docker Desktop
- **Mac users (Apple Silicon M1/M2/M3):** Download the Apple Silicon version specifically
- If you run into trouble, contact the instructor — a cloud VM option is available

**QGIS**
- Download: [qgis.org/en/site/forusers/download.html](https://qgis.org/en/site/forusers/download.html)
- Install the **Long Term Release (LTR)** — currently QGIS 3.28 or later
- Do **not** install QGIS 2.x

**Anaconda**
- Download: [anaconda.com/download](https://www.anaconda.com/download)
- Install the **Python 3.x, 64-bit** version
- This installs Python, the Spyder IDE, and Jupyter Notebook all in one package

### 4] Test Docker

Open a Terminal (Mac/Linux) or PowerShell (Windows) and run:

```
docker version
```

If Docker Desktop is installed and running, you will see version information. If you see an error, make sure Docker Desktop is open (it runs in the system tray).

### 5] Fill In the Survey File

In your GitHub repository, click on the file `README.md` (or the survey file in the repo) and click the pencil icon to edit it. Fill in your answers to all questions:

- Your **NetID**, **GitHub username**, and **Docker Hub username**
- Your **operating system**, **RAM**, and **free disk space**
- **Version numbers** for all four installed applications (check Help → About in each app)
- **Paste the output** of `docker version` from Step 4

Once you have filled in all fields:
1. Scroll down and click **Commit changes**
2. Commit to a new branch named `survey`
3. Open a Pull Request from `survey` → `main`

---

## Final Checklist

- [ ] GitHub account created and username filled in **(2 points)**
- [ ] Docker Hub account created and username filled in **(2 points)**
- [ ] All four applications installed and version numbers filled in **(4 points)**
- [ ] `docker version` output pasted in the survey **(1 point)**
- [ ] Pull Request open from `survey` → `main` **(1 point)**

**Total: 10 Points**

---


---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    └── README.md  ← survey file — fill in all fields
```

**Files you create/modify on your `survey` branch:**

```
    └── README.md  ← completed with your account usernames, OS info, and software versions
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder for this assignment.
