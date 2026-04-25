# Instructions for Assignment 3-2: Spatial Python with GeoPandas — Spatial Join

## Overview

In Assignment 2-2 you performed a spatial join in QGIS using a graphical interface. In this assignment you will reproduce that exact same analysis entirely in Python using `geopandas`. This reveals a crucial insight: GIS operations are not magic built into desktop applications — they are algorithms that can be expressed in code, automated, and applied to thousands of files without human interaction. A Python spatial join that takes 10 lines of code can process a million features overnight; the QGIS version requires manual interaction every time.

**You will:**
- Download NYC borough and street pavement rating shapefiles
- Write a complete Python script performing the spatial join
- Summarize mean pavement ratings by borough
- Produce a choropleth map
- Submit your script and a screenshot

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Download the Data

Download and extract the following two datasets (the same ones used in the QGIS tutorial):

- **NYC Boroughs:** [qgistutorials.com/downloads/nybb_19a.zip](http://www.qgistutorials.com/downloads/nybb_19a.zip)
- **Street Pavement Ratings:** [qgistutorials.com/downloads/V_SSS_SEGMENTRATING_1.zip](http://www.qgistutorials.com/downloads/V_SSS_SEGMENTRATING_1.zip)

Extract both zip files. Note the full path to each `.shp` file — you will need these paths in your script.

### 3] Write `spatial_join.py`

Open Spyder (from the `geo37` environment). Create a new file named `spatial_join.py` and write your script following the steps below. Run each section as you write it and inspect results in the Variable Explorer.

**Step 1 — Import Libraries**
```python
import geopandas
import matplotlib.pyplot as plt
```

**Step 2 — Load and Explore the Data**
```python
nybb = geopandas.read_file('/path/to/nybb_19a/nybb.shp')
print(nybb)
nybb.plot()
plt.show()

vss = geopandas.read_file('/path/to/V_SSS_SEGMENTRATING_1/dot_V_SSS_SEGMENTRATING_1_20190129.shp')
print(vss)
vss.plot()
plt.show()
```
Update the paths to match where you saved the data.

**Step 3 — Filter Out Unrated Streets**
```python
print(vss['RatingWord'].unique())
vss_sub = vss[vss['RatingWord'] != 'NR']
print(f"Original: {vss.shape[0]} rows, Filtered: {vss_sub.shape[0]} rows")
```

**Step 4 — Perform the Spatial Join**
```python
nybb_with_vss = geopandas.sjoin(nybb, vss_sub, how='inner', predicate='intersects')
print(nybb_with_vss.head())
```

> **Note:** Use `predicate='intersects'` — not `op='intersects'`. The `op` parameter was deprecated in geopandas 0.10 and removed in 1.0.

**Step 5 — Summarize Mean Rating by Borough**
```python
mean_rating_by_boro = nybb_with_vss.groupby(['BoroCode'])['Rating_B'].mean()
print(mean_rating_by_boro)
```

**Step 6 — Join Summary Back and Plot**
```python
nybb_with_mean_ratings = nybb.merge(mean_rating_by_boro, on='BoroCode')
nybb_with_mean_ratings.plot(column='Rating_B', legend=True)
plt.title('Mean Pavement Rating by NYC Borough')
plt.show()
```

### 4] Take a Screenshot

After your final choropleth map appears, take a full screenshot of your Spyder workspace showing the code, the map plot, and ideally the Variable Explorer. Save it as `spatial_join.png`.

### 5] Submit via Pull Request

1. Create a branch named `geopandas-join`
2. Add `spatial_join.py` and `spatial_join.png` to the repository
3. Commit with message: `Add spatial join script and screenshot`
4. Open a Pull Request from `geopandas-join` → `main`

---

## Final Checklist

- [ ] `spatial_join.py` — complete, runnable script that performs all 6 steps **(20 points)**
- [ ] `spatial_join.png` — Spyder screenshot showing the final choropleth map **(20 points)**

**Total: 40 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md              ← assignment reference
    ├── LICENSE                ← MIT license
    └── software-setup-win.md  ← Windows-specific setup notes
```

**Files you create/modify on your `geopandas-join` branch:**

```
    ├── spatial_join.py   ← complete script performing all 6 steps
    └── spatial_join.png  ← Spyder screenshot with final choropleth map
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
