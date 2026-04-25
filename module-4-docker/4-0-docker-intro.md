# Instructions for Assignment 4-0: Introduction to Docker

## Overview

Docker is the industry-standard tool for packaging applications into portable, self-contained units called containers. Instead of installing software directly on your machine — where it can conflict with other programs or behave differently on different operating systems — Docker lets you bundle an application and all its dependencies into a single image that runs identically anywhere. In Modules 5, 6, and 7 you will run PostGIS, GeoServer, and a web server all as Docker containers. This assignment builds the foundation.

**You will:**
- Read the official Docker "Get Started" documentation and follow the examples
- Answer 10 short-answer questions about Docker concepts
- Create a Docker volume and capture a screenshot
- Publish a Docker image to Docker Hub

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Watch and Read Background Material

**Video (8 min):** [youtube.com/watch?v=YFl2mCHdv24](https://www.youtube.com/watch?v=YFl2mCHdv24)
This overview explains what Docker is and why it matters before you dive into the documentation.

**Article:** [docker.com/resources/what-container](https://www.docker.com/resources/what-container)
Read the "What is a Container?" article.

### 3] Work Through the Docker "Get Started" Tutorial

Follow the official Docker documentation. Work through the examples on your own computer — you will need to do so to answer the questions and take the screenshot.

| Section | URL |
|---------|-----|
| Part 1 — Orientation | [docs.docker.com/get-started/](https://docs.docker.com/get-started/) |
| Part 2 — Build and Push Your First Image | [docs.docker.com/get-started/introduction/build-and-push-first-image/](https://docs.docker.com/get-started/introduction/build-and-push-first-image/) |
| Volumes Overview | [docs.docker.com/storage/volumes/](https://docs.docker.com/storage/volumes/) |

> **Port note:** The current tutorial uses port **8080** (e.g., `docker run -p 8080:8080 ...`). If you see port 4000 mentioned in older resources, use 8080 instead.

### 4] Create `answers.txt` and Answer the Questions

Create a plain text file named `answers.txt` in your repository. Number each answer clearly. **(4 points each)**

1. What is your Docker Hub username? Your instructor will run `docker run -p 8080:8080 your_username/getting-started` to verify your image is published.

2. What is Docker?

3. What is a Docker container?

4. What is a Docker image?

5. What is a Docker volume?

6. What is port-forwarding (port mapping)? In `docker run -p 8080:8080`, which port is on your computer and which is inside the container?

7. What is a Docker tag?

8. What is a Docker layer?

9. What is the difference between a Docker tag and a Docker image ID?

10. What is the difference between Docker Hub, a Docker repository, and a Docker image?

### 5] Capture the Volume Inspect Screenshot

While working through the Volumes documentation, create a volume named `my-vol` and run:

```
docker volume inspect my-vol
```

Take a screenshot of your terminal showing the output. Name it `screencap-volume-inspect.png`.

### 6] Publish Your Docker Image

After completing Part 2 of the "Get Started" tutorial:
1. Your image should be tagged with your Docker Hub username
2. Push it to Docker Hub: `docker push your_username/getting-started`
3. Verify it appears at `hub.docker.com/u/your_username`

### 7] Submit via Pull Request

1. Create a branch named `solution`
2. Add `answers.txt` and `screencap-volume-inspect.png`
3. Commit with message: `Add Docker intro answers and volume inspect screenshot`
4. Open a Pull Request from `solution` → `main`

---

## Final Checklist

- [ ] `answers.txt` with answers to all 10 questions **(40 points)**
- [ ] `screencap-volume-inspect.png` showing `docker volume inspect my-vol` output **(10 points)**
- [ ] Docker image published to Docker Hub (instructor will verify) **(10 points)**

**Total: 60 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md               ← assignment reference
    ├── docker-installation.md  ← installation help and tips
    └── LICENSE                 ← MIT license
```

**Files you create/modify on your `solution` branch:**

```
    ├── answers.txt                   ← answers to all 10 questions
    └── screencap-volume-inspect.png  ← terminal showing docker volume inspect output
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
