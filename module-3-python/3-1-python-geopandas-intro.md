# Instructions for Assignment 3-1: Spatial Python with GeoPandas — Introduction

## Overview

GeoPandas extends pandas DataFrames with a geometry column, turning each row of a table into a mappable spatial feature — a point, line, or polygon. Because GeoPandas inherits everything from pandas, every filtering, grouping, and merging operation you learned in the pandas assignment works exactly the same way; you just gain a bonus column containing geometries. This assignment walks you through the official GeoPandas introduction tutorial using New York City borough data.

**You will:**
- Install GeoPandas in your `geo37` conda environment
- Load a shapefile into a GeoDataFrame in Spyder
- Compute distances between geometries
- Extract centroids and create buffer geometries
- Capture screenshots at four milestones

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Install GeoPandas

1. Open **Anaconda Navigator**
2. Go to **Environments** tab → select `geo37`
3. Change the dropdown from `Installed` to `All`
4. Search for `geopandas`
5. Check the box next to it and click **Apply**
6. Anaconda will resolve all dependencies (shapely, pyproj, fiona) automatically — this may take a few minutes

Verify the installation: in Spyder's console, type:
```python
import geopandas
print(geopandas.__version__)
```

### 3] Work Through the GeoPandas Introduction Tutorial

Navigate to: [geopandas.org/en/stable/getting_started/introduction.html](https://geopandas.org/en/stable/getting_started/introduction.html)

Work through each section in order in Spyder. The tutorial uses NYC borough data that is bundled with GeoPandas — no download required. Access it with:

```python
import geopandas
path = geopandas.datasets.get_path('nybb')
gdf = geopandas.read_file(path)
```

After each section, use the Variable Explorer to inspect your GeoDataFrame and add `plt.show()` after each `.plot()` call to display the plot.

### 4] Capture the Four Required Screenshots

**Screenshot 1 — `screencap-workspace-gdf.png`**
Take this immediately after reading the NYC boroughs shapefile into a GeoDataFrame named `gdf`. Your Spyder workspace should show `gdf` in the Variable Explorer with its rows and geometry column visible.

**Screenshot 2 — `screencap-gdf-dist.png`**
Take this after computing the distance from each borough geometry to the first borough (`gdf.geometry.iloc[0]`). Your workspace should display a Series showing the distance values. Note: this file must include the `.png` extension.

**Screenshot 3 — `screencap-gdf-centroids.png`**
Take this after extracting centroids using `gdf.centroid` and plotting them. The plot should show points — not polygons.

**Screenshot 4 — `screencap-gdf-buffered-centroid.png`**
Take this after creating buffered centroid geometries using `.buffer()` and plotting them. The plot should show circular buffered areas around each centroid.

### 5] Submit via Pull Request

1. Create a branch named `geopandas`
2. Add all four screenshots to the repository
3. Commit with message: `Add GeoPandas intro screenshots`
4. Open a Pull Request from `geopandas` → `main`

---

## Final Checklist

- [ ] `screencap-workspace-gdf.png` — GeoDataFrame visible in Variable Explorer **(10 points)**
- [ ] `screencap-gdf-dist.png` — distance values displayed (file has `.png` extension) **(10 points)**
- [ ] `screencap-gdf-centroids.png` — centroid points plotted **(10 points)**
- [ ] `screencap-gdf-buffered-centroid.png` — buffered centroid circles plotted **(10 points)**

**Total: 40 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md              ← assignment reference
    ├── spyder_desktop.py      ← starter script — reference for Spyder setup
    ├── required_files.txt     ← list of expected deliverables
    ├── launch_spyder.png      ← reference — how to launch Spyder
    ├── local_scaling.png      ← reference — scaling settings
    ├── shared_directory.png   ← reference — shared directory setup
    └── software-setup-win.md  ← Windows-specific setup notes
```

**Files you create/modify on your `geopandas` branch:**

```
    ├── screencap-workspace-gdf.png          ← GeoDataFrame in Variable Explorer
    ├── screencap-gdf-dist.png               ← distance values displayed (include .png extension)
    ├── screencap-gdf-centroids.png          ← centroid points plotted
    └── screencap-gdf-buffered-centroid.png  ← buffered centroid circles plotted
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
