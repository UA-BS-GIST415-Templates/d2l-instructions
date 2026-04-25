# Instructions for Assignment 5-1: Introduction to PostGIS

## Overview

PostGIS turns PostgreSQL into a full spatial database capable of answering geographic questions in SQL — "how many subway stations are within walking distance of each neighborhood?" — against millions of records in seconds. This is the foundation of enterprise GIS: instead of loading data into a desktop application, you query it from a database. In this assignment you will import New York City open data into PostGIS and work through 19 SQL exercises spanning simple queries, geometry functions, spatial relationships, and spatial joins.

**You will:**
- Set up a Docker network and restart PostGIS on it
- Create an NYC database and import 5 shapefiles using `shp2pgsql`
- Work through sections 6–14 of the PostGIS workshop
- Answer 19 spatial SQL questions
- Submit your answers via Pull Request

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Create the gist415 Docker Network

```
docker network create gist415
```

This shared network allows multiple containers to communicate with each other by hostname. If you see "network already exists," that is fine.

### 3] Restart PostGIS on the Network

Stop any running PostGIS containers, then start a new one with the network and a name. Replace `$DATA_DIR` with your data directory path from Assignment 5-0:

```
docker run -d \
  -p 25432:5432 \
  -e POSTGRES_PASSWORD=postgres \
  -v $DATA_DIR/postgres_data/data:/var/lib/postgresql/data \
  --network gist415 \
  --name postgis \
  postgis/postgis
```

The `--name postgis` sets the container's hostname on the network — other containers will use `postgis` as the address to connect to this database.

### 4] Download the NYC Workshop Data

Download the NYC PostGIS workshop dataset from the course resources or from:
[github.com/ua-gist-open-source/postgis-workshops](https://github.com/ua-gist-open-source/postgis-workshops)

Unzip the data. Note the path to the `data/` folder — you will need it in the import commands below. **Do not save this inside your PostGIS volume directory.**

### 5] Create the NYC Database and Enable PostGIS

In PgAdmin, right-click **Databases** → **Create → Database** → name it `nyc`.

Connect to the `nyc` database, open the Query Tool, and run:
```sql
CREATE EXTENSION postgis;
```

### 6] Import the NYC Shapefiles

Run each command below in your terminal. Replace `$DATA_PATH` with the full path to the unzipped data folder (e.g., `C:/Users/yourname/Downloads/postgis-workshop/data`):

```
docker run --network gist415 -v $DATA_PATH:/data --entrypoint sh postgis/postgis \
  -c "shp2pgsql -s 26918 -c -g geom /data/nyc_census_blocks.shp public.nyc_census_blocks | psql -h postgis -U postgres -d nyc"

docker run --network gist415 -v $DATA_PATH:/data --entrypoint sh postgis/postgis \
  -c "shp2pgsql -s 26918 -c -g geom /data/nyc_homicides.shp public.nyc_homicides | psql -h postgis -U postgres -d nyc"

docker run --network gist415 -v $DATA_PATH:/data --entrypoint sh postgis/postgis \
  -c "shp2pgsql -s 26918 -c -g geom /data/nyc_neighborhoods.shp public.nyc_neighborhoods | psql -h postgis -U postgres -d nyc"

docker run --network gist415 -v $DATA_PATH:/data --entrypoint sh postgis/postgis \
  -c "shp2pgsql -s 26918 -c -g geom /data/nyc_streets.shp public.nyc_streets | psql -h postgis -U postgres -d nyc"

docker run --network gist415 -v $DATA_PATH:/data --entrypoint sh postgis/postgis \
  -c "shp2pgsql -s 26918 -c -g geom /data/nyc_subway_stations.shp public.nyc_subway_stations | psql -h postgis -U postgres -d nyc"
```

Verify the import in PgAdmin by expanding the `nyc` database → Schemas → public → Tables. You should see all five tables.

### 7] Work Through the Workshop and Answer the Questions

Open the workshop at:
**[ua-gist-open-source.github.io/postgis-workshops/postgis-intro/](https://ua-gist-open-source.github.io/postgis-workshops/postgis-intro/)**

Read Sections 6–14. Use the **Query Tool** in PgAdmin to write and execute each query. Save your answers in a file named `answers.md` in your repository.

**Simple SQL Exercises (Section 8)**
1. What is the Asian population of New York City?
2. What is the population of Manhattan?
3. For each borough, what percentage of the population is Black?

**Geometry Exercises (Section 10)**
4. What is the area of the New Brighton neighborhood?
5. What is the area of the Bronx in acres?
6. How many census blocks do NOT have a hole in them?
7. What is the total length of streets in miles?
8. How long is 5th Ave?
9. What is the JSON representation of the boundary of Soho?
10. How many polygons are in the Coney Island multipolygon?
11. What are the 5 longest roads in NYC?

**Spatial Relationships Exercises (Section 12)**
12. What is the geometry value for the street named S Oxford St?
13. What neighborhood and borough is S Oxford St in?
14. What streets does S Oxford St join with?
15. Approximately how many people live within 50 meters of S Oxford St?

**Spatial Joins Exercises (Section 14)**
16. What subway stations are in East Village? What route?
17. What neighborhoods are served by the 4 train?
18. How many people live in the Financial District?
19. What are the population densities (people/km²) of East Village and West Village?

### 8] Submit via Pull Request

1. Create a branch named `postgis`
2. Add your `answers.md`
3. Commit with message: `Add PostGIS intro answers`
4. Open a Pull Request from `postgis` → `main`

---

## Final Checklist

- [ ] `answers.md` with answers to all 19 questions **(38 points — 2 pts each)**
- [ ] Pull Request open from `postgis` → `main` **(2 points)**

**Total: 40 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md                ← assignment reference
    ├── CHEAT.md                 ← PostGIS SQL cheat sheet — use this!
    ├── installing.md            ← environment setup notes
    ├── Dockerfile               ← container setup reference
    ├── scripts/populate_nyc.sh  ← helper script for NYC data import
    └── screenshots/             ← 19 reference screenshots for the workshop steps
```

**Files you create/modify on your `postgis` branch:**

```
    └── answers.md  ← answers to all 19 spatial SQL questions
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
