# Instructions for Assignment 3-4: Spatial Python with Jupyter Notebooks

## Overview

Jupyter Notebooks offer a fundamentally different approach to Python than Spyder. Instead of one large script, a notebook is divided into cells you run one at a time — each cell displays its output (a table, map, chart, or number) directly below the code that produced it. This makes Jupyter ideal for exploratory analysis and sharing methods with others. In this assignment you will work through three provided example notebooks and then independently build your own spatial analysis notebook answering a real question about City of Tucson water barricades.

**You will:**
- Launch Jupyter Notebook from Anaconda
- Run three provided example notebooks
- Download City of Tucson open data
- Build your own notebook performing a spatial join and choropleth map
- Submit four screenshots via Pull Request

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Install Additional Libraries

In Anaconda Navigator, select the `geo37` environment and install:
- `fiona` — via `conda install -c conda-forge fiona`
- `rasterstats` — via `conda install -c conda-forge rasterstats`
- `jupyter` — via `conda install jupyter`

### 3] Launch Jupyter Notebook

1. In Anaconda Navigator, select the `geo37` environment
2. Click **Home** tab
3. Click **Launch** under **Jupyter Notebook**
4. Your browser opens with the Jupyter file browser (the server runs in a terminal window in the background — do not close it)
5. Navigate to the directory where you cloned this repository
6. You will see the `.ipynb` notebook files listed — click any to open it

> **Useful shortcut:** `Shift+Enter` runs the current cell and moves to the next one. This is the most important Jupyter keyboard shortcut.

### 4] Work Through Notebook 1 — `hello.ipynb`

Open `hello.ipynb` and run all cells from top to bottom using `Shift+Enter`. This introductory notebook demonstrates basic Python syntax, variable assignment, and output inside Jupyter.

**Screenshot `screencap-hello.png`:** Take a screenshot of your browser showing the final state of the notebook with all cells run and their outputs visible.

### 5] Work Through Notebook 2 — `California Housing.ipynb`

Open `California Housing.ipynb` and run all cells. This notebook loads California census housing data into a GeoDataFrame and produces a choropleth map of median home values by census tract.

**Screenshot `screencap-california-housing.png`:** Take a screenshot showing the final choropleth map rendered at the bottom of the notebook.

### 6] Work Through Notebook 3 — `streetlights-assignment.ipynb`

Open `streetlights-assignment.ipynb` and run all cells. This notebook performs a spatial join between City of Tucson streetlight points and city district polygons, counts streetlights per district, and produces a choropleth map.

**Screenshot `screencap-streetlights.png`:** Take a screenshot showing the final choropleth map.

### 7] Build Your Own Notebook — Wards & Barricades

**Background:** Your uncle recently moved to Tucson and experienced his first monsoon. He was concerned about how flooding barricades were deployed across the city. Your job is to create a ward-by-ward count of water barricades as a choropleth map.

**Download the data:**
- **Water Barricades (Points):** Search [gisdata.tucsonaz.gov](https://gisdata.tucsonaz.gov) for "operation splash"
- **City Wards (Polygons):** Search [gisdata.tucsonaz.gov](https://gisdata.tucsonaz.gov) for "city wards"

**Build the notebook:**
1. Copy `streetlights-assignment.ipynb` and rename it `wards-barricades.ipynb`
2. Modify it to use your downloaded ward and barricade data
3. Your notebook must include these steps:

```python
# Step 1 — Spatial join: assign each barricade to its ward
barricades_with_ward = geopandas.sjoin(barricades, wards, how='inner', predicate='within')

# Step 2 — Count barricades per ward
barricade_count = barricades_with_ward.groupby('WARD')['geometry'].count().reset_index()
barricade_count.columns = ['WARD', 'barricade_count']

# Step 3 — Merge counts back to ward polygons
wards_with_count = wards.merge(barricade_count, on='WARD')

# Step 4 — Plot choropleth
wards_with_count.plot(column='barricade_count', legend=True, cmap='YlOrRd')
```

> **Note:** Inspect your data first using `.columns` and `.head()` — the actual field names in your downloaded data may differ from `WARD`. Adjust column names to match.
>
> **CRS tip:** If `sjoin` returns an empty result, both layers must be in the same CRS. Check with `.crs` and reproject if needed: `barricades = barricades.to_crs(wards.crs)`

**Screenshot `screencap-wards.png`:** Take a screenshot of your browser showing the final choropleth map of barricade counts by ward.

### 8] Submit via Pull Request

1. Create a branch named `assignment`
2. Add all four screenshots and `wards-barricades.ipynb`
3. Commit with message: `Add Jupyter notebook screenshots and wards-barricades notebook`
4. Open a Pull Request from `assignment` → `main`

---

## Final Checklist

- [ ] `screencap-hello.png` — all cells run in hello.ipynb **(10 points)**
- [ ] `screencap-california-housing.png` — choropleth map visible in California Housing notebook **(10 points)**
- [ ] `screencap-streetlights.png` — choropleth map visible in streetlights notebook **(10 points)**
- [ ] `screencap-wards.png` — final choropleth map of barricades by ward **(10 points)**

**Total: 40 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md                      ← assignment reference
    ├── hello.ipynb                    ← introductory notebook — run all cells
    ├── California Housing.ipynb       ← housing choropleth notebook — run all cells
    ├── airports.ipynb                 ← airports notebook — reference
    ├── streetlights-assignment.ipynb  ← streetlights spatial join notebook — run all cells
    └── data/                          ← sample datasets for the provided notebooks
```

**Files you create/modify on your `assignment` branch:**

```
    ├── wards-barricades.ipynb            ← your spatial join notebook for Tucson water barricades
    ├── screencap-hello.png               ← hello.ipynb with all cells run
    ├── screencap-california-housing.png  ← choropleth map from California Housing notebook
    ├── screencap-streetlights.png        ← choropleth map from streetlights notebook
    └── screencap-wards.png               ← final choropleth of barricades by ward
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
