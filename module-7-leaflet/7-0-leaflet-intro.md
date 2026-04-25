# Instructions for Assignment 7-0: Web Mapping with Leaflet

## Overview

Leaflet is the most widely used open source JavaScript library for interactive web maps. Unlike desktop GIS (QGIS) or server-side analysis (PostGIS), Leaflet runs entirely in the user's web browser — rendering map tiles, handling pan/zoom, and displaying data layers using HTML and JavaScript. In this assignment you will build a complete three-tier GIS web application: PostGIS stores the data, GeoServer serves it as OGC web services, and Leaflet renders it as an interactive browser map — all running together via Docker Compose.

**You will:**
- Run a Leaflet map from a starter file and customize its location
- Package the map inside an nginx Docker container
- Add your GeoServer WMS layer to the Leaflet map
- Integrate everything into a Docker Compose stack with all three services
- Capture screenshots documenting your working application

---

## Prerequisites

- PostGIS running with the `arizona` OSM database (from Assignment 5-1)
- GeoServer running with the `osm:osm` Layer Group (from Assignment 6-2)
- Docker network `gist415` created

---

## Tasks

### 1] Accept the Assignment

Click the GitHub Classroom assignment link provided in D2L to get your personal copy of the repository.

### 2] Create a Branch Named `leaflet`

All your work for this assignment goes on a branch named `leaflet`.

### 3] Open the Starter Map

A file named `getting-started.html` is provided in the repository. Open it directly in your browser (double-click the file) and confirm you see an interactive Leaflet map. This file does not require a server to run locally — it loads Leaflet from a CDN.

Read the Leaflet quick-start guide to understand the code: [leafletjs.com/examples/quick-start/](https://leafletjs.com/examples/quick-start/)

### 4] Build and Run the Docker Container

A `Dockerfile` is included that copies `getting-started.html` into an **nginx** web server container. This is how the map will eventually be served as part of the full stack.

Build the image (replace `your_username` with your Docker Hub username):
```
docker build . -t your_username/leaflet-intro
```

Run it:
```
docker run -p 8880:80 --rm --name leaflet-intro your_username/leaflet-intro
```

Open [http://localhost:8880/getting-started.html](http://localhost:8880/getting-started.html) in your browser.

### 5] Customize the Map Location

The starter map is centered on Hawaii. Change it to **Tucson, Arizona** (or any location you choose).

Find this line in `getting-started.html`:
```javascript
var map = new L.Map('map', { center: new L.LatLng(21.38, -157.8), zoom: 6, ... });
```

Change the coordinates. Tucson is approximately `32.22, -110.97`. Use zoom level 11–12 for a city view.

After editing, rebuild the image and restart the container:
```
docker build . -t your_username/leaflet-intro
docker run -p 8880:80 --rm --name leaflet-intro your_username/leaflet-intro
```

**Screenshot `screenshot-getting-started.png`:** Take a screenshot of the browser showing your map centered on your chosen location.

### 6] Add Your GeoServer WMS Layer

Read the Leaflet WMS tutorial: [leafletjs.com/examples/wms/wms.html](https://leafletjs.com/examples/wms/wms.html)

Create a new file named `geoserver.html`. Copy the contents of `getting-started.html` as your starting point. After the code that adds the base tile layer, add these lines:

```javascript
var wmsLayer = L.tileLayer.wms("http://localhost:8280/geoserver/osm/wms", {
    layers: 'osm:osm',
    format: 'image/png',
    transparent: true
});
map.addLayer(wmsLayer);
```

Open `geoserver.html` directly in your browser to verify the WMS layer loads on top of the base map.

> **Tip:** If the WMS layer doesn't appear, open Developer Tools (F12) → Console to see error messages. Verify GeoServer is running and your `osm:osm` layer group exists.

### 7] Add geoserver.html to the Dockerfile

Edit `Dockerfile` and add:
```dockerfile
COPY geoserver.html /usr/share/nginx/html/geoserver.html
```

Rebuild the image:
```
docker build . -t your_username/leaflet-intro
```

### 8] Add the Leaflet Service to Docker Compose

Copy your `docker-compose.yml` from Assignment 6-0 into this repository. Add a `leaflet` service at the same indentation level as `postgis` and `geoserver`:

```yaml
  leaflet:
    image: your_username/leaflet-intro
    container_name: leaflet
    ports:
      - "8880:80"
    depends_on:
      - geoserver
```

> **YAML note:** Use `container_name` (underscore), not `container-name`. Indentation must use spaces — not tabs.

Shut down any running containers, then bring up the full stack:
```
docker compose up -d
```

Wait for GeoServer to fully start (check `docker compose logs geoserver`), then open:
[http://localhost:8880/geoserver.html](http://localhost:8880/geoserver.html)

You should see your Leaflet map with the GeoServer WMS layer overlaid.

**Screenshot `docker-compose-geoserver-screenshot.png`:** Take a screenshot of the browser showing the WMS layer served through Docker Compose.

### 9] Submit via Pull Request

1. Add all five deliverables to your `leaflet` branch
2. Commit with message: `Add Leaflet web map with GeoServer WMS integration`
3. Open a Pull Request from `leaflet` → `main`

---

## Final Checklist

- [ ] `screenshot-getting-started.png` — browser showing customized map location **(10 points)**
- [ ] `docker-compose.yml` — updated with `leaflet` service added **(10 points)**
- [ ] `geoserver.html` — Leaflet map with GeoServer WMS layer **(20 points)**
- [ ] `Dockerfile` — updated to copy `geoserver.html` into the nginx image **(10 points)**
- [ ] `docker-compose-geoserver-screenshot.png` — browser showing WMS layer via Docker Compose **(10 points)**

**Total: 60 Points**

---

## Repository Contents

**Provided in the template when you accept the assignment:**

```
    ├── README.md             ← assignment reference
    ├── getting-started.html  ← starter Leaflet map centered on Hawaii — you will move it
    ├── Dockerfile            ← nginx container setup — you will modify this
    └── INITIALIZING.md       ← setup help if prerequisites are not met
```

**Files you create/modify on your `leaflet` branch:**

```
    ├── screenshot-getting-started.png           ← browser showing your customized map location
    ├── geoserver.html                           ← Leaflet map with GeoServer WMS layer overlaid
    ├── docker-compose.yml                       ← three-service stack (postgis + geoserver + leaflet)
    ├── Dockerfile                               ← updated to copy geoserver.html into the nginx image
    └── docker-compose-geoserver-screenshot.png  ← browser showing WMS layer via Docker Compose
```

---

## Submission

Submit the URL of your Pull Request in the D2L submission folder.
