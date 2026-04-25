# Instructions for Assignment 2-1: QGIS Hurricane Analysis

## Overview

Hurricane mapping combines real-world emergency management data with GIS analysis skills. In this assignment you will download official NOAA hurricane track data, join it with census and demographic information, and produce a series of maps that communicate the storm's path, affected areas, and population exposure. This is the kind of analysis that GIS professionals produce for emergency response agencies and news organizations.

**You will:**
- Download and prepare NOAA hurricane track and intensity data
- Style point, line, and polygon layers to communicate storm information
- Perform an attribute join between storm data and demographic data
- Create a final map with proper cartographic elements
- Submit a written reflection alongside your maps

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Download the Required Data

Download the following datasets. Save them to a folder on your computer (not inside the repository yet).

**Hurricane Track Data (NOAA):**
Go to [nhc.noaa.gov/gis/](https://www.nhc.noaa.gov/gis/) and download the Best Track data for **Hurricane Ida (2021)**. Look for the shapefile download link under the "Best Track Data (HURDAT2)" or "GIS Data" section. The file names will include `al092021` (Ida's storm ID).

You need:
- Track line shapefile (storm path)
- Track points shapefile (intensity at each observation)
- Wind radii or cone of uncertainty shapefile

**US States / Counties (Census):**
Download state or county boundaries from [census.gov/geographies/mapping-files](https://www.census.gov/geographies/mapping-files.html) (TIGER/Line Shapefiles → States or Counties).

> **If data links have changed:** Search [nhc.noaa.gov](https://nhc.noaa.gov) for "Ida 2021 GIS data." All NOAA hurricane data is publicly available — the specific URL may have moved.

### 3] Load and Explore Data in QGIS

1. Open QGIS and create a new project
2. Use **Layer → Add Layer → Add Vector Layer** to load all your shapefiles
3. Open the Attribute Table for the track points layer and identify the columns that store:
   - Wind speed (maximum sustained winds)
   - Storm category or status
   - Date/time of observation

### 4] Style Your Layers

Apply meaningful symbology:

**Track Line:** Use a solid dark line to show the storm path. Add arrows or graduated thickness to show direction if you know how.

**Track Points:** Use **Categorized** or **Graduated** styling based on wind speed or storm category. Use a color ramp from yellow (tropical storm) to dark red (major hurricane) to communicate intensity.

**Affected States/Counties:** Style with a light neutral fill so the storm layers stand out on top.

### 5] Perform an Attribute Join

Join demographic or geographic data to the affected counties:
1. Add a CSV or tabular data source with county-level population data
2. Use **Layer Properties → Joins** to join on a shared field (e.g., FIPS code or county name)
3. Verify the join worked by opening the Attribute Table

### 6] Create Your Final Map

Open the **Print Layout** (Project → New Print Layout):
1. Add a **map frame** showing the storm track over the southeastern US
2. Add a **title:** "Hurricane Ida (2021) Track and Intensity"
3. Add a **legend** explaining your symbology
4. Add a **scale bar** and **north arrow**
5. Add a **data source note** crediting NOAA

Export the layout as `map-hurricane-ida.png`.

### 7] Write a Short Reflection

In the repository's `README.md`, add a section titled "Reflection" and write 4–6 sentences addressing:
- What does the map communicate about Hurricane Ida's path and intensity?
- What challenges did you encounter with the data or QGIS?
- How might this type of map be used in an emergency management context?

### 8] Submit via Pull Request

1. Create a branch named `assignment`
2. Add all screenshots and your updated `README.md`
3. Commit and open a Pull Request from `assignment` → `main`

---

## Final Checklist

- [ ] Track and intensity data loaded and styled with graduated/categorized symbology **(8 points)**
- [ ] Attribute join completed between storm data and demographic/geographic data **(6 points)**
- [ ] `map-hurricane-ida.png` exported with title, legend, scale bar, and north arrow **(8 points)**
- [ ] `screencap-qgis-workspace.png` showing QGIS with layers panel and map visible **(4 points)**
- [ ] Reflection written in `README.md` (4–6 sentences) **(8 points)**
- [ ] Pull Request open from `assignment` → `main` **(6 points)**

**Total: 40 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md                                ← add your reflection here
    ├── hurricane_gis_products.png               ← reference — example hurricane GIS products
    ├── hurricane_laura_advisory_archive.png     ← reference — advisory archive example
    ├── hurricane_laura_forecast_advisories.png  ← reference — forecast cone example
    └── hurricane_sergio_map.png                 ← reference — sample map layout
```

**Files you create/modify on your `assignment` branch:**

```
    ├── README.md                     ← updated with your 4–6 sentence reflection
    ├── map-hurricane-ida.png         ← final map with title, legend, scale bar
    └── screencap-qgis-workspace.png  ← QGIS window with styled layers visible
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
