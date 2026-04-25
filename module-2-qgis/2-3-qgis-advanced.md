# Instructions for Assignment 2-3: QGIS Advanced

## Overview

Advanced QGIS skills include automating workflows with the Graphical Modeler, writing Python expressions in the PyQGIS console, and performing complex multi-step spatial analyses. In this assignment you will work through a piracy hotspot analysis — identifying geographic clusters of pirate attacks using kernel density estimation and spatial statistics. You will also explore QGIS automation tools to understand how GIS workflows can be scripted and repeated.

**You will:**
- Download and load real maritime piracy incident data
- Perform kernel density estimation to identify attack hotspots
- Style results with professional cartographic techniques
- Explore the QGIS Graphical Modeler
- Submit maps and a reflection

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Complete the Hotspot Analysis Tutorial

Follow the tutorial at:
**[qgistutorials.com/en/docs/3/hotspot_analysis.html](https://www.qgistutorials.com/en/docs/3/hotspot_analysis.html)**

This tutorial uses point data representing maritime piracy incidents to produce a heatmap showing where attacks are most concentrated. Work through each step carefully.

Key steps in the tutorial:
1. Download the piracy incident point data
2. Load it in QGIS and explore the attribute table
3. Run **Heatmap (Kernel Density Estimation)** from the Processing Toolbox
4. Style the output raster using a meaningful color ramp (e.g., from transparent/blue for low density to red/yellow for high density)
5. Overlay the heatmap on a basemap or country boundary layer for context

> **QGIS 3.x note:** The Heatmap tool is in **Processing Toolbox → Interpolation → Heatmap (Kernel Density Estimation)**. Adjust the radius parameter to experiment with the level of detail vs. smoothing in your output.

**Screenshot `screencap-piracy-hotspots.png`:** After the heatmap is styled and overlaid on geographic context, take a full screenshot of the QGIS window showing the map canvas and layers panel.

### 3] Explore the Graphical Modeler

The QGIS Graphical Modeler lets you chain processing tools into a reusable workflow — like a flowchart for GIS analysis.

1. Open the Graphical Modeler: **Processing → Graphical Modeler**
2. Create a simple model that takes a vector layer as input and runs any processing algorithm (e.g., Buffer or Centroid)
3. Add at least two processing steps connected together
4. Run the model on a test layer

**Screenshot `screencap-model.png`:** Take a screenshot of the Graphical Modeler showing your model diagram with at least two connected steps.

### 4] Write a Short Reflection

Edit the `README.md` in your repository and add a "Reflection" section with 4–6 sentences addressing:
- Where are piracy attacks most concentrated geographically? What might explain this pattern?
- How does kernel density estimation differ from simply plotting raw points?
- How could the Graphical Modeler save time on a real GIS project with many repeated steps?

### 5] Submit via Pull Request

1. Create a branch named `assignment`
2. Add both screenshots and your updated `README.md`
3. Commit and open a Pull Request from `assignment` → `main`

---

## Final Checklist

- [ ] `screencap-piracy-hotspots.png` — heatmap styled over geographic context **(15 points)**
- [ ] `screencap-model.png` — Graphical Modeler showing a two-step connected model **(10 points)**
- [ ] Reflection in `README.md` (4–6 sentences, all three questions addressed) **(10 points)**
- [ ] Pull Request open from `assignment` → `main` **(5 points)**

**Total: 40 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md  ← add your reflection here
    └── LICENSE    ← MIT license
```

**Files you create/modify on your `assignment` branch:**

```
    ├── README.md                      ← updated with your 4–6 sentence reflection
    ├── screencap-piracy-hotspots.png  ← heatmap over geographic context
    └── screencap-model.png            ← Graphical Modeler with two connected steps
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
