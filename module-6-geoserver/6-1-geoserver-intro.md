# Instructions for Assignment 6-1: Introduction to GeoServer

## Overview

GeoServer is an open source server that publishes geospatial data as OGC-compliant web services — WMS (Web Map Service), WFS (Web Feature Service), and WMTS (Web Map Tile Service). These are the standard protocols that allow GIS data to be consumed by QGIS, web browsers, and other applications regardless of what software produced the data. In this assignment you will explore GeoServer's web administration interface, connect to it from QGIS, customize layer styles, and understand the difference between WMS and WMTS tile caching.

**You will:**
- Connect to your local GeoServer instance
- Explore WMS and WFS GetCapabilities requests
- Add GeoServer layers to QGIS
- Customize layer symbology and upload it as an SLD style
- Explore GeoWebCache and WMTS tiling
- Answer 12 short-answer questions

---

## Prerequisites

GeoServer must be running at [http://localhost:8280/geoserver/web](http://localhost:8280/geoserver/web). Start it using `docker compose up` from Assignment 6-0 if it is not already running.

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Create a Branch and `answers.md`

Create a branch named `geoserver`. Create a new file in the repository named `answers.md` — you will add your answers here as you work through the steps below.

### 3] Read the Background Material

Read the following Wikipedia and GeoServer documentation pages before starting. These give you the vocabulary for the questions below.

- [Open Geospatial Consortium (Wikipedia)](https://en.wikipedia.org/wiki/Open_Geospatial_Consortium)
- [WMS (Wikipedia)](https://en.wikipedia.org/wiki/Web_Map_Service)
- [WFS (Wikipedia)](https://en.wikipedia.org/wiki/Web_Feature_Service)
- [SLD (Wikipedia)](https://en.wikipedia.org/wiki/Styled_Layer_Descriptor)
- [GeoServer Web Admin Interface](https://docs.geoserver.org/stable/en/user/index.html#web-admin)

### 4] Explore WMS GetCapabilities

1. In GeoServer's left menu, click **Demos**
2. From the dropdown, select `WMS_getCapabilities.url`
3. Click **Submit** — note the URL that appears
4. Copy the URL and paste it in a new browser tab to view the XML document

**Q1:** What is the URL of the WMS GetCapabilities request? Paste it in `answers.md`.

### 5] Connect GeoServer WMS to QGIS

1. Open QGIS
2. Go to **Layer → Add Layer → Add WMS/WMTS Layer**
3. Click **New** and paste the WMS GetCapabilities URL
4. Click **Connect**, select all layers with the `sf:` namespace, and click **Add**

### 6] Explore WFS GetCapabilities

1. Back in GeoServer Demos, select `WFS_getCapabilities.url`
2. Copy the URL and paste it in a new browser tab

**Q2:** What is the URL of the WFS GetCapabilities request?

### 7] Add a WFS Layer and Customize Symbology

1. In QGIS, go to **Layer → Add Layer → Add WFS Layer**
2. Create a new connection using the WFS GetCapabilities URL
3. Add the `sf:archsites` layer

In the layer Properties:
- Enable **Labels** using the `str1` attribute
- Change the symbol to a **triangle** of any color

### 8] Save the Style as an SLD and Upload to GeoServer

1. In QGIS Layer Properties → Style → click **Save Style** → choose **SLD File**
2. Name it `archsites.sld` and save it

In GeoServer:
1. Click **Styles** → **Add a new style**
2. Name: `archsites`, Workspace: `sf`
3. Click **Choose File** → select your `archsites.sld`
4. Click **Upload** → **Validate** → **Submit**

Associate the style with the layer:
1. Click **Layers** → click `sf:archsites` → **Publishing** tab
2. Change Default Style to `sf:archsites`
3. Click **Save**

**Q3:** Submit a screenshot of the Layer Preview showing your updated archsites symbology. Name it `screencap-archsites.png`.

### 9] Work with Layer Groups

1. In GeoServer, click **Layer Groups** → click `spearfish`
2. Scroll down to see the layer order
3. Move `sf:sfdem` to position 3
4. Click **Save**
5. View the result in Layer Preview → OpenLayers

**Q4:** What does drawing order refer to? Which layer goes on top — the first or the last in the list?

**Q5:** Submit a screenshot of the Layer Preview with `sf:sfdem` as the 3rd layer. Name it `screencap-layergroup.png`.

### 10] Compare WMS Single-Tile vs. Tiled Requests

1. Open the Layer Preview for the `spearfish` layer group in OpenLayers
2. Open your browser Developer Tools (F12) → **Network** tab
3. With Tiling set to **Single Tile**, pan/zoom and copy one request URL

**Q6:** What is the WMS URL for the single-tiled request?

4. Switch Tiling to **Tiled**, pan/zoom, and copy one tile request URL

**Q7:** What is the WMS URL for one tiled request? What is the image size?

### 11] Explore GeoWebCache and WMTS

1. In GeoServer left menu → **Tile Caching → Caching Defaults**
2. Click **Go to the embedded GeoWebCache home page**
3. Click **A list of all the layers and automatic demos**
4. Find the `spearfish` layer group → click **png**
5. With Developer Tools open, zoom/pan and copy a WMTS tile URL

**Q8:** What is a sample WMTS URL? What level does it refer to? What fields are unique to WMTS vs. WMS URLs?

**Q9:** In the zoomed-out view, what are the TileCol and TileRow values?

**Q10:** In a zoomed-in view, what are the TileCol and TileRow values?

**Q11:** Why do TileCol and TileRow differ so much for the same map location at different zoom levels?

**Q12:** What does the number after `EPSG:4326` in the TileMatrix field represent? (`%3A` is a colon `:`)

### 12] Submit via Pull Request

1. Add `answers.md`, `screencap-archsites.png`, and `screencap-layergroup.png` to your `geoserver` branch
2. Commit with message: `Add GeoServer intro answers and screenshots`
3. Open a Pull Request from `geoserver` → `main`

---

## Final Checklist

- [ ] `answers.md` with answers to Q1–Q12 **(24 points — 2 pts each)**
- [ ] `screencap-archsites.png` — Layer Preview with custom triangle symbology **(3 points)**
- [ ] `screencap-layergroup.png` — Layer Preview with sfdem as 3rd layer **(3 points)**

**Total: 30 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md        ← answer the questions in this file
    ├── docker-notes.md  ← Docker setup reference
    ├── install.md       ← GeoServer installation notes
    └── screenshots/     ← 40+ reference screenshots guiding you through the GeoServer UI
```

**Files you create/modify on your `geoserver` branch:**

```
    ├── answers.md                ← answers to Q1–Q12
    ├── screencap-archsites.png   ← Layer Preview with custom triangle symbology
    └── screencap-layergroup.png  ← Layer Preview with sfdem as 3rd layer
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
