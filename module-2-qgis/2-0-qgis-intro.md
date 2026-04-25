# Instructions for Assignment 2-0: QGIS Introduction

## Overview

QGIS is the leading open source desktop GIS application, used by government agencies, NGOs, researchers, and GIS professionals worldwide. In this assignment you will work through the official GeoPandas introduction tutorial on QGIS to learn its fundamental operations: loading data, inspecting attributes, computing geometric properties, and creating spatial visualizations. You will take screenshots at four key milestones to document your progress.

**You will:**
- Install QGIS and set up a workspace in Spyder
- Load vector data into a GeoDataFrame
- Compute distances and centroids
- Create buffer geometries
- Submit four screenshots via Pull Request

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Install QGIS

If not already installed from Assignment 0-1:

1. Go to [qgis.org/en/site/forusers/download.html](https://qgis.org/en/site/forusers/download.html)
2. Download the **Long Term Release (LTR)** — currently QGIS **3.28** or later
3. Run the installer (accept all defaults)
4. Launch QGIS to confirm it opens

> **Note:** Do not install QGIS 2.x — the tutorials in this course are written for QGIS 3.x. The interfaces differ significantly.

### 3] Work Through the QGIS Introduction Tutorial

Open QGIS and follow the tutorial at:

**[qgistutorials.com/en/docs/3/making_a_map.html](https://www.qgistutorials.com/en/docs/3/making_a_map.html)**

This tutorial walks you through loading data, exploring the Layers panel, styling features, and creating a print layout. Work through each step carefully.

> **Important for QGIS 3.28:** Some toolbar and menu locations may differ slightly from tutorial screenshots. If you cannot find a tool, check the **Processing Toolbox** (Processing menu → Toolbox).

### 4] Take the Required Screenshots

You must capture **four screenshots** at specific points. For each screenshot, your full QGIS window must be visible including the Layers Panel, Map Canvas, and menu bar.

**Screenshot 1 — `screencap-map.png`**
After adding your first layer and seeing it displayed on the map canvas. The Layers panel should show the layer name.

**Screenshot 2 — `screencap-attribute-table.png`**
After opening the Attribute Table for one of your layers (right-click the layer → Open Attribute Table). The table should be visible with data rows.

**Screenshot 3 — `screencap-styled.png`**
After applying a custom style to a layer (changing colors, symbols, or using a categorized/graduated renderer). The map should reflect your styling.

**Screenshot 4 — `screencap-layout.png`**
After creating a Print Layout with at least: a map frame, a title text box, and a north arrow or scale bar. The Layout Designer window should be visible.

### 5] Upload Screenshots to Your Repository

1. Create a branch named `assignment`
2. Upload all four screenshot files to the repository root
3. Commit with message: `Add QGIS intro screenshots`
4. Open a Pull Request from `assignment` → `main`

---

## Final Checklist

- [ ] `screencap-map.png` — layer loaded and visible on map canvas **(10 points)**
- [ ] `screencap-attribute-table.png` — attribute table open with data **(10 points)**
- [ ] `screencap-styled.png` — custom styling applied to a layer **(10 points)**
- [ ] `screencap-layout.png` — print layout with title, map, and scale/north arrow **(10 points)**

**Total: 40 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md                                   ← assignment reference
    └── .github/workflows/check_required_files.yml  ← auto-checks your submitted files
```

**Files you create/modify on your `assignment` branch:**

```
    ├── screencap-map.png              ← layer loaded on map canvas
    ├── screencap-attribute-table.png  ← attribute table open with data
    ├── screencap-styled.png           ← custom styling applied
    └── screencap-layout.png           ← print layout with title, map, and scale bar
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
