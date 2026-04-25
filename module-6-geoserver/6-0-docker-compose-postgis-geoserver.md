# Instructions for Assignment 6-0: Docker Compose — PostGIS + GeoServer

## Overview

So far you have started Docker containers one at a time with long `docker run` commands. Docker Compose lets you define an entire multi-container application in a single YAML file and launch everything with one command: `docker compose up`. This is how real-world GIS stacks are deployed — a config file describes which services to run, how they connect, and where data is stored. In this assignment you will configure and run a two-container stack: PostGIS (spatial database) and GeoServer (OGC web map server).

**You will:**
- Read the Docker Compose documentation
- Edit the provided `docker-compose.yml` to point volumes at your data directories
- Launch PostGIS and GeoServer together with `docker compose up`
- Capture a screenshot showing both containers running

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Read the Docker Compose Overview

Read: [docs.docker.com/compose/](https://docs.docker.com/compose/)

Pay attention to how services, volumes, and networks are defined. You will be editing a real `docker-compose.yml` file with this structure.

### 3] Create the gist415 Network (if not already done)

```
docker network create gist415
```

### 4] Stop and Remove Any Running Containers

Before running Docker Compose, stop any containers from previous assignments that might conflict on the same ports:

```
docker container ls -a
docker stop CONTAINER_ID
docker rm CONTAINER_ID
```

Or use Docker Desktop to stop all containers.

### 5] Edit `docker-compose.yml`

Open the `docker-compose.yml` file in this repository in a text editor.

Find the **`postgis`** service. Update the volume path to match your computer. Replace `c:/gist415_data` with the actual directory where you want to store your database data:

**Windows example:**
```yaml
volumes:
  - c:/YOUR_PATH/postgres_data/data:/var/lib/postgresql/data
```

**Mac/Linux example:**
```yaml
volumes:
  - /Users/yourname/YOUR_PATH/postgres_data/data:/var/lib/postgresql/data
```

Do the same for the **`geoserver`** service:
```yaml
volumes:
  - c:/YOUR_PATH/geoserver_data/data_dir:/opt/geoserver/data_dir
```

> **Important:** Only change the part before `/postgres_data/data` or `/geoserver_data/data_dir`. The rest of the path must remain exactly as written — this is where those applications look for their data inside the container.

Save the file.

### 6] Run Docker Compose

From your terminal, navigate to the repository directory and run:

```
docker compose up
```

> **Note:** Use `docker compose` (with a space) — this is Docker Compose v2, which is built into modern Docker Desktop. If you have an older installation that only recognizes `docker-compose` (with a hyphen), update Docker Desktop.

Watch the output from both containers stream to your terminal. GeoServer takes 60–120 seconds to fully initialize — it is a Java application.

Once running, verify:
- **GeoServer:** Open [http://localhost:8280/geoserver/web](http://localhost:8280/geoserver/web) in your browser (login: `admin` / `geoserver`)
- **PostGIS:** Connect via PgAdmin to `localhost:25432`

**Screenshot `compose_screenshot.png`:** Take a screenshot of your terminal showing the `docker compose up` output with logs from both containers running.

### 7] Submit via Pull Request

1. Create a branch named `compose`
2. Add `compose_screenshot.png` and your edited `docker-compose.yml`
3. Commit with message: `Add Docker Compose configuration and screenshot`
4. Open a Pull Request from `compose` → `main`

---

## Final Checklist

- [ ] `docker-compose.yml` edited with correct volume paths for your computer **(10 points)**
- [ ] `compose_screenshot.png` — terminal showing `docker compose up` with both containers active **(20 points)**

**Total: 30 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md           ← assignment reference
    ├── docker-compose.yml  ← starting compose config — edit the volume paths
    ├── Dockerfile          ← container reference
    └── populate.sh         ← helper script
```

**Files you create/modify on your `compose` branch:**

```
    ├── docker-compose.yml      ← edited with your local volume paths
    └── compose_screenshot.png  ← terminal showing docker compose up with both containers
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
