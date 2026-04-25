# Instructions for Assignment 3-3: Python Programming with Rasterio

## Overview

`rasterio` is the standard Python library for reading, writing, and analyzing geospatial raster data — the same kind of grid-of-pixels format used by satellite imagery, elevation models, and climate data. In this assignment you will stream a real Landsat 8 multispectral satellite scene directly from a public AWS S3 bucket, explore raster metadata, calculate vegetation and water spectral indices (NDVI and mNDWI), and write a custom visualization. You will also answer conceptual questions about raster data and cloud storage.

**You will:**
- Install rasterio and pyproj in your `geo37` environment
- Work through a rasterio tutorial with real Landsat 8 imagery
- Calculate NDVI and write your own mNDWI function
- Answer 10 short-answer questions about raster concepts
- Produce two screenshots and a complete Python script

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Install Required Libraries

In Anaconda Navigator, select the `geo37` environment and install:
- `rasterio` (version 1.3 or later)
- `pyproj` (version 3.x)

Or from the conda terminal:
```
conda activate geo37
conda install -c conda-forge rasterio pyproj
```

### 3] Work Through the Rasterio Tutorial

Follow the tutorial at:
**[geohackweek.github.io/raster/04-workingwithrasters/](https://geohackweek.github.io/raster/04-workingwithrasters/)**

> **Backup:** If that URL is unavailable, use [earthdatascience.org/courses/use-data-open-source-python/intro-raster-data-python/](https://www.earthdatascience.org/courses/use-data-open-source-python/intro-raster-data-python/) which covers the same concepts.

As you work through the tutorial, save all your code in a file named `landsat.py`. This file is a deliverable.

### 4] Answer the Questions

Edit the `README.md` in your repository and write your answers below each question. Aim for 2–4 sentences per answer.

**Q1 — rasterio profile type:**
After opening a Landsat raster with `rasterio.open()` and printing `src.profile`, what Python `type` is `src.profile`?

**Q2 — profile key-value pairs:**
List the key-value pairs in `src.profile` and explain what each one means. What does `crs` tell you? What does `transform` describe? What do `width` and `height` represent?

**Q3 — masking NoData values:**
Explain what `thumbnail[thumbnail == 0] = np.nan` does and why it is necessary.

**Q4 — Cloud Optimized GeoTIFF (COG):**
What is a COG and why would you use one instead of a regular GeoTIFF when working with large files in cloud storage like AWS S3?

**Q5 — Decimation:**
What is decimation in the context of raster data? How does rasterio use it to efficiently read overview (reduced-resolution) versions of large rasters?

**Q6 — Calculate mNDWI (Independent Task):**
The tutorial walks through NDVI = (NIR - Red) / (NIR + Red) using Landsat 8 Bands 5 and 4.

Write a function `calc_ndwi()` that calculates the Modified Normalized Difference Water Index:
`mNDWI = (Green - SWIR) / (Green + SWIR)`

For Landsat 8: Green = Band 3, SWIR = Band 6.

Add this function to `landsat.py`, call it, and plot the result.

Paste your function in the README answer for Q6.

**Screenshot `screencap_mndwi.png`:** Take a screenshot of the mNDWI plot.

**Q7 — pyproj:**
What is `pyproj` used for? Have you used another library in this course that can do coordinate transformations? Name it and compare.

**Q8 — Image coordinates vs. real-world coordinates:**
How can you use rasterio to translate between pixel coordinates (row, column) and geographic coordinates (latitude/longitude)? Name the rasterio method and explain how it works.

**Q9 — Custom NDVI difference visualization (Independent Task):**
Modify the NDVI difference plot from the tutorial to produce a single standalone plot (not a subplot) using a colormap NOT used anywhere in the tutorial. Add a colorbar legend. Include the code in `landsat.py` and take a screenshot.

**Screenshot `screencap_ndvi_difference.png`:** Take a screenshot of your custom NDVI difference plot.

What colormap did you choose and why?

**Q10 — Reprojection:**
Reproject the Landsat scene to **California State Plane Zone 3 (EPSG:2227)**. Include the reprojection code in `landsat.py`.

### 5] Submit via Pull Request

1. Create a branch named `rasterio`
2. Add `README.md` (with all answers), `landsat.py`, `screencap_mndwi.png`, and `screencap_ndvi_difference.png`
3. Commit with message: `Add rasterio assignment — script, screenshots, and answers`
4. Open a Pull Request from `rasterio` → `main`

---

## Final Checklist

- [ ] `README.md` with answers to all 10 questions **(10 points)**
- [ ] `screencap_mndwi.png` — mNDWI result plotted as an image **(10 points)**
- [ ] `screencap_ndvi_difference.png` — custom colormap NDVI difference with colorbar **(10 points)**
- [ ] `landsat.py` — complete script including `calc_ndwi()`, custom visualization, and reprojection **(10 points)**

**Total: 40 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    └── README.md  ← answer the questions in this file
```

**Files you create/modify on your `rasterio` branch:**

```
    ├── README.md                      ← updated with answers to Q1–Q10
    ├── landsat.py                     ← complete script with calc_ndwi(), custom viz, and reprojection
    ├── screencap_mndwi.png            ← mNDWI result plotted
    └── screencap_ndvi_difference.png  ← custom colormap NDVI difference with colorbar
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
