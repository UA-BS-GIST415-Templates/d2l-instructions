# Instructions for Assignment 2-2: QGIS Intermediate

## Overview

This assignment builds on your QGIS foundation by working through three intermediate tutorials that introduce spatial analysis and data visualization techniques used in real GIS projects. You will perform a spatial join (connecting data from two layers based on geographic location), create a heatmap to visualize point density, and work with raster data and interpolation. These are among the most commonly used analytical techniques in professional GIS work.

**You will:**
- Perform a spatial join between two vector layers
- Create a heatmap from point data
- Interpolate a raster surface from point measurements
- Capture screenshots at each milestone
- Submit via Pull Request

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Complete Tutorial 1 — Performing Spatial Joins

Follow the tutorial at:
**[qgistutorials.com/en/docs/3/performing_spatial_joins.html](https://www.qgistutorials.com/en/docs/3/performing_spatial_joins.html)**

This tutorial joins NYC borough boundaries to street pavement rating data so you can summarize ratings by borough. Work through each step.

> **QGIS 3.x note:** Use the **Processing Toolbox** (Processing → Toolbox → search "Join attributes by location") rather than the Vector menu if the tutorial's menu path doesn't match your version.

**Screenshot `screencap-spatial-join.png`:** After the join is complete, take a screenshot showing the joined layer in the map canvas with the attribute table visible, showing the joined fields.

### 3] Complete Tutorial 2 — Heatmaps

Follow the tutorial at:
**[qgistutorials.com/en/docs/3/creating_heatmaps.html](https://www.qgistutorials.com/en/docs/3/creating_heatmaps.html)**

This tutorial creates a heatmap raster from point data to visualize where activity is concentrated. You will use the Heatmap (Kernel Density Estimation) tool in the Processing Toolbox.

> **QGIS 3.x note:** The Heatmap tool is in **Processing Toolbox → Interpolation → Heatmap (Kernel Density Estimation)**, not as a layer renderer. This differs from older tutorials.

**Screenshot `screencap-heatmap.png`:** After the heatmap raster is displayed on the map with a color ramp applied, take a full screenshot.

### 4] Complete Tutorial 3 — Raster Interpolation

Follow the tutorial at:
**[qgistutorials.com/en/docs/3/interpolating_point_data.html](https://www.qgistutorials.com/en/docs/3/interpolating_point_data.html)**

This tutorial interpolates a continuous raster surface (such as elevation or precipitation) from a set of sample point measurements using IDW (Inverse Distance Weighting) interpolation.

> **QGIS 3.x note:** Use **Processing Toolbox → Interpolation → IDW Interpolation** for this step.

**Screenshot `screencap-interpolation.png`:** After the interpolated raster is displayed and styled with a color ramp, take a full screenshot.

### 5] Submit via Pull Request

1. Create a branch named `assignment`
2. Add all three screenshots to the repository
3. Commit with message: `Add QGIS intermediate screenshots`
4. Open a Pull Request from `assignment` → `main`

---

## Final Checklist

- [ ] `screencap-spatial-join.png` — joined layer visible with attribute table showing joined fields **(10 points)**
- [ ] `screencap-heatmap.png` — heatmap raster displayed with color ramp **(10 points)**
- [ ] `screencap-interpolation.png` — interpolated raster displayed with color ramp **(10 points)**

**Total: 30 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md  ← assignment reference
    └── LICENSE    ← MIT license
```

**Files you create/modify on your `assignment` branch:**

```
    ├── screencap-spatial-join.png   ← joined layer with attribute table visible
    ├── screencap-heatmap.png        ← heatmap raster with color ramp
    └── screencap-interpolation.png  ← interpolated raster with color ramp
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
