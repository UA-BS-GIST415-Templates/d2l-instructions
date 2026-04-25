# Instructions for Assignment 5-0: PostGIS Docker Setup

## Overview

PostGIS is the spatial extension for PostgreSQL — the database engine that powers most production GIS backends worldwide. Instead of installing PostgreSQL directly on your computer (which can conflict with other software and is hard to clean up), you will run it inside a Docker container. This is also how it would be run on a real server. By the end of this assignment, you will have a persistent PostGIS database running on your computer, connected to PgAdmin, with data that survives container restarts.

**You will:**
- Pull the official PostGIS Docker image
- Run a PostGIS container without a volume (to see why persistence matters)
- Configure a volume so data persists across container restarts
- Connect to the database using PgAdmin
- Capture screenshots documenting your setup

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Install PgAdmin 4

PgAdmin is the graphical client for connecting to and managing PostgreSQL/PostGIS databases. Download and install it from:
[pgadmin.org/download/](https://www.pgadmin.org/download/)

### 3] Pull the PostGIS Docker Image

Open a terminal (Mac/Linux) or PowerShell (Windows) and run:

```
docker pull postgis/postgis
```

> **Important:** Use `postgis/postgis` — this is the official, actively maintained image from the PostGIS development team. Do not use `mdillon/postgis`, which is abandoned and unmaintained.

### 4] Run a Quick Test (No Volume)

Start a container to verify the image works:

```
docker run -p 25432:5432 -e POSTGRES_PASSWORD=postgres postgis/postgis
```

Watch the terminal output. When you see:
```
database system is ready to accept connections
```
PostgreSQL is running. Press `Ctrl+C` to stop it.

The `-p 25432:5432` maps the container's port 5432 to port 25432 on your computer. We use 25432 (not the default 5432) to avoid conflicts with any other PostgreSQL installation on your machine.

### 5] Create a Table and Test Persistence

With the container running, connect via PgAdmin (see Step 6 for connection details) and in the Query Tool run:

```sql
CREATE TABLE test_persistence (id SERIAL PRIMARY KEY, name TEXT);
INSERT INTO test_persistence (name) VALUES ('Hello PostGIS');
```

Now stop and remove the container, restart it, and reconnect. Is the table still there?

It should be gone — that is the problem volumes solve.

### 6] Connect to the Database with PgAdmin

Open PgAdmin. On first launch, set a master password (this is PgAdmin's own password, not the database).

**Add a new server connection:**
1. Right-click **Servers** → **Register → Server**
2. **General tab → Name:** `localhost:25432`
3. **Connection tab:**
   - Host: `localhost`
   - Port: `25432`
   - Username: `postgres`
   - Password: `postgres`
4. Click **Save**

**Screenshot `screenshot_connection.png`:** Take a screenshot of PgAdmin showing the active connection to the PostGIS container.

### 7] Configure a Persistent Volume

Stop and remove the running container. Then run with a volume so your data persists:

Replace `$DATA_DIR` with an actual path on your computer (e.g., `C:/gist415_data` on Windows or `/Users/yourname/gist415_data` on Mac).

```
docker run -d \
  --name postgis \
  -e POSTGRES_PASSWORD=postgres \
  -v $DATA_DIR/postgres_data/data:/var/lib/postgresql/data \
  -p 25432:5432 \
  postgis/postgis
```

Verify the container starts with `docker ps`.

**Screenshot `data_dir.png`:** In Explorer (Windows) or Finder (Mac), navigate to `$DATA_DIR/postgres_data/data`. Take a screenshot showing the folder path and its contents (PostgreSQL config/data files created automatically by the container).

Reconnect in PgAdmin. Recreate the test table, restart the container, reconnect, and verify the table still exists this time.

**Screenshot `screenshot_table.png`:** Take a screenshot of PgAdmin showing the test table still present after a container restart.

### 8] Submit via Pull Request

1. Create a branch named `solution`
2. Add all three screenshots
3. Commit with message: `Add PostGIS setup screenshots`
4. Open a Pull Request from `solution` → `main`

---

## Final Checklist

- [ ] `data_dir.png` — local `postgres_data/data` directory showing contents **(10 points)**
- [ ] `screenshot_connection.png` — PgAdmin showing active connection **(10 points)**
- [ ] `screenshot_table.png` — PgAdmin showing test table persisted after container restart **(10 points)**
- [ ] Pull Request open from `solution` → `main` **(10 points)**

**Total: 40 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md                             ← assignment reference
    ├── screenshot_pgadmin_create_server.png  ← guide — PgAdmin 'Create Server' dialog
    ├── screenshot_pgadmin_connection_1.png   ← guide — connection details page 1
    ├── screenshot_pgadmin_connection_2.png   ← guide — connection details page 2
    └── screenshot_pgadmin_connected.png      ← guide — successful connection example
```

**Files you create/modify on your `solution` branch:**

```
    ├── data_dir.png               ← Explorer/Finder showing postgres_data/data folder contents
    ├── screenshot_connection.png  ← PgAdmin showing active connection
    └── screenshot_table.png       ← PgAdmin showing test table persisted after restart
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
