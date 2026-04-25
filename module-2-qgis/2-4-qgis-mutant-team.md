# Instructions for Assignment 2-4: QGIS Mutant Team Analysis

## Overview

This assignment applies intermediate GIS skills to a complete spatial analysis workflow using City of Tucson data. You will join tabular data to geographic features, reproject layers into an appropriate local coordinate system, perform a spatial join, and produce a professional choropleth map. This end-to-end workflow — from raw data to final map — mirrors what GIS analysts do in real projects.

**You will:**
- Download City of Tucson spatial data
- Reproject layers to a local coordinate system (UTM Zone 12N)
- Join tabular data to a spatial layer
- Perform a spatial join and summarize results
- Produce a final choropleth map with proper cartographic elements

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Download the Required Data

You need two datasets for this assignment. Contact your instructor for download links if the datasets are not already in the repository, or download from the City of Tucson Open GIS Data Portal at [gisdata.tucsonaz.gov](https://gisdata.tucsonaz.gov).

You will need:
- **City of Tucson Wards** (polygon boundaries for the 6 city council wards)
- **A point or tabular dataset** provided by the instructor (e.g., permits, service calls, or code violations by address)

Save all data to a local folder on your computer.

### 3] Load and Explore Data in QGIS

1. Open a new QGIS project
2. Load both datasets using **Layer → Add Layer**
3. Open the Attribute Table for each layer and identify:
   - The field you will use for the join (e.g., ward number, address, or census ID)
   - The numeric field you want to visualize in the final map

### 4] Reproject to UTM Zone 12N (EPSG:26912)

Geographic data downloaded from the web is often in WGS84 (EPSG:4326) — degrees of latitude/longitude. For analysis involving distances or areas within Tucson, you should work in a projected coordinate system.

Reproject each layer to **UTM Zone 12N, NAD83 (EPSG:26912)**:
1. Right-click the layer → **Export → Save Features As**
2. Set the CRS to **EPSG:26912**
3. Save to a new file
4. Reload the reprojected file and verify the CRS shown in the bottom status bar

> **Why EPSG:26912?** This is the standard projected CRS for southern Arizona. It preserves distances and areas accurately for Tucson-area analysis. Do not use EPSG:4326 for spatial analysis — degree-based coordinates distort distances.

### 5] Perform a Spatial Join

Join the point data to the ward polygons so that each ward knows how many points fall within it:

1. Open **Processing Toolbox → Vector general → Join attributes by location (summary)**
2. Set:
   - Input layer: Wards (polygons)
   - Join layer: Point data
   - Geometric predicate: `intersects` or `within`
   - Fields to summarize: the count field
   - Summaries: `count`
3. Run the tool and open the result's attribute table to verify the count column

### 6] Create a Choropleth Map

Style the joined wards layer by count:
1. Open Layer Properties → Symbology
2. Select **Graduated** renderer
3. Column: the count field from the join
4. Mode: Natural Breaks (Jenks) or Quantile
5. Color ramp: choose one that communicates high vs. low values clearly (e.g., YlOrRd)
6. Click **Classify** then **Apply**

### 7] Create Your Final Map Layout

Open **Project → New Print Layout:**
1. Add a **map frame** showing Tucson wards with your choropleth
2. Add a **title** describing what the map shows
3. Add a **legend** with the count ranges and colors
4. Add a **scale bar** and **north arrow**
5. Add a **data source** note

Export as `map-tucson-wards.png`.

### 8] Submit via Pull Request

1. Create a branch named `assignment`
2. Add `map-tucson-wards.png` and a screenshot of your QGIS workspace (`screencap-qgis.png`)
3. Commit and open a Pull Request from `assignment` → `main`

---

## Final Checklist

- [ ] Layers reprojected to EPSG:26912 and CRS verified **(8 points)**
- [ ] Spatial join completed with count field in the ward attribute table **(10 points)**
- [ ] `map-tucson-wards.png` — choropleth with title, legend, scale bar, north arrow **(14 points)**
- [ ] `screencap-qgis.png` — QGIS workspace showing layers panel and styled map **(4 points)**
- [ ] Pull Request open from `assignment` → `main` **(4 points)**

**Total: 40 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md                           ← assignment reference
    ├── Join-Attribs-location.md            ← guide — how to join by attribute
    ├── PBF198-Secret_Mutant_Hero_Team.jpg  ← reference image
    ├── field_calculator.png                ← reference — field calculator screenshot
    ├── join by attribute.jpg               ← reference — attribute join example
    ├── join_processing.png                 ← reference — processing join screenshot
    └── sample_screenshot.png               ← reference — example final map
```

**Files you create/modify on your `assignment` branch:**

```
    ├── map-tucson-wards.png  ← choropleth map with title, legend, scale, north arrow
    └── screencap-qgis.png    ← QGIS workspace with styled layers
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
