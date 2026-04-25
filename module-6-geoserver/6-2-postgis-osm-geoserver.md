# Instructions for Assignment 6-2: PostGIS to GeoServer

## Overview

GeoServer most commonly serves data from spatial databases. Using PostGIS as a backend means GeoServer always serves the most current data — update a record in the database and it is immediately reflected in what GeoServer serves, with no file re-imports required. This is the architecture behind most production web GIS systems. In this assignment you will import OpenStreetMap data for Arizona into PostGIS, publish it through GeoServer, create custom styles in QGIS, and build a Layer Group showing a complete web map of Tucson.

**You will:**
- Import Arizona OSM data into your PostGIS database
- Create a GeoServer workspace, data store, and publish multiple layers
- Create SLD style files in QGIS for three layers
- Upload styles to GeoServer and associate them with layers
- Create a Layer Group and capture screenshots

---

## Prerequisites

- PostGIS and GeoServer running via `docker compose` from Assignment 6-0
- The `gist415` Docker network active
- QGIS installed
- PgAdmin connected to PostGIS

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Create a Branch Named `osm`

Create a branch named `osm` in your repository. All your deliverables will go on this branch.

### 3] Import Arizona OSM Data into PostGIS

With PostGIS running on the `gist415` network, run:

```
docker run --network gist415 \
  -e STATE=arizona \
  -e DATABASE=arizona \
  aaryno/populate-docker-geo populate-postgis.sh
```

This downloads Arizona OpenStreetMap data from Geofabrik and imports it into a database named `arizona` in your PostGIS instance. You will see many `INSERT 0 1` lines — this takes several minutes.

Verify in PgAdmin by connecting to the `arizona` database and confirming tables like `roads`, `landuse`, `pois`, and `buildings_a` exist.

### 4] Create a GeoServer Workspace Named `osm`

Open GeoServer at [http://localhost:8280/geoserver/web](http://localhost:8280/geoserver/web) (login: `admin` / `geoserver`).

1. Left menu → **Workspaces → Add new workspace**
2. Name: `osm`, Namespace URI: `osm`
3. Check **Default workspace**
4. Click **Submit**

### 5] Create a PostGIS Data Store Named `osm`

1. Left menu → **Stores → Add new store → PostGIS**
2. Workspace: `osm`, Data Source Name: `osm`
3. Host: `postgis` ← this is the container hostname on the `gist415` network
4. Port: `5432`, Database: `arizona`
5. User: `postgres`, Password: `postgres`
6. Click **Save**

### 6] Publish Layers

After saving the data store, GeoServer lists your PostGIS tables. Click **Publish** for each of these layers:
`buildings_a`, `landuse`, `pois`, `roads`, `waterways`, `water_a`, `places`

For each layer:
1. Scroll to **Bounding Boxes** → click **Compute from data** then **Compute from native bounds**
2. Click **Save**

Verify each layer renders in **Layer Preview** before moving on.

### 7] Create SLD Styles in QGIS

Open QGIS. Add your PostGIS layers via **Layer → Add Layer → Add PostGIS Layers** (connect to `localhost:25432`, database `arizona`).

For the **`landuse`**, **`roads`**, and **`pois`** layers:
1. Right-click the layer → **Properties → Symbology**
2. Choose **Categorized** renderer, select an appropriate column (e.g., `type`)
3. Click **Classify** to load all unique values and customize colors
4. At the bottom, click **Style → Save Style → SLD Style File**
5. Name the file to match the table: `landuse.sld`, `roads.sld`, `pois.sld`

### 8] Upload Styles to GeoServer

In GeoServer, for each SLD file:
1. Left menu → **Styles → Add a new style**
2. Name: matching table name (e.g., `landuse`), Workspace: `osm`
3. Click **Choose File** → select the SLD file → **Upload**
4. Click **Validate** then **Submit**

Associate each style with its layer:
1. Left menu → **Layers** → click the layer name → **Publishing** tab
2. Under WMS Settings, change Default Style to your uploaded style
3. Click **Save**

### 9] Create a Layer Group

1. Left menu → **Layer Groups → Add new layer group**
2. Name: `osm`, Title: `OSM Arizona`, Workspace: `osm`
3. Add all published layers
4. Arrange so polygon layers (buildings_a, landuse, water_a) are at the **top** of the list (drawn first = underneath) and line/point layers (roads, pois, places) are at the **bottom** (drawn last = on top)
5. Click **Generate Bounds** then **Save**

### 10] Capture Deliverable Screenshots

**GeoServer screenshot:** Layer Preview → `osm:osm` → OpenLayers. Zoom into Tucson. Take a screenshot and name it `geoserver_layer_group_preview.png`.

**QGIS screenshot:** In QGIS, add the `osm:osm` Layer Group via WMS (use the GetCapabilities URL from GeoServer Demos). Take a screenshot of the QGIS desktop showing the layer list and the map. Name it `qgis_layer_group_preview.png`.

### 11] Submit via Pull Request

1. Add all five SLD files and two screenshots to the `osm` branch
2. Commit with message: `Add OSM layers, SLDs, and GeoServer screenshots`
3. Open a Pull Request from `osm` → `main`

---

## Final Checklist

- [ ] `landuse.sld` — SLD style file for the landuse layer **(5 points)**
- [ ] `roads.sld` — SLD style file for the roads layer **(5 points)**
- [ ] `pois.sld` — SLD style file for the pois layer **(5 points)**
- [ ] `geoserver_layer_group_preview.png` — OpenLayers preview zoomed into Tucson **(5 points)**
- [ ] `qgis_layer_group_preview.png` — QGIS view of the OSM Layer Group via WMS **(5 points)**
- [ ] Pull Request open from `osm` → `main` **(5 points)**

**Total: 30 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md           ← assignment reference
    ├── required_files.txt  ← list of expected deliverables
    └── screenshots/        ← step-by-step reference screenshots for GeoServer configuration
```

**Files you create/modify on your `osm` branch:**

```
    ├── landuse.sld                        ← SLD style file for the landuse layer
    ├── roads.sld                          ← SLD style file for the roads layer
    ├── pois.sld                           ← SLD style file for the pois layer
    ├── geoserver_layer_group_preview.png  ← OpenLayers preview zoomed into Tucson
    └── qgis_layer_group_preview.png       ← QGIS view of the OSM Layer Group via WMS
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
