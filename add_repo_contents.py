#!/usr/bin/env python3
"""Add 'Repository Contents' sections to all D2L instruction markdown files."""

import os
import re

BASE = os.path.dirname(__file__)

# Each entry: (md_path, branch_name, provided_files, student_files)
# provided_files: list of (filename, description)
# student_files: list of (filename, description)  -- files student creates/modifies

ASSIGNMENTS = {
    "module-0-orientation/hello-world.md": {
        "branch": "intro",
        "provided": [
            ("README.md", "fill in your introduction here"),
        ],
        "student": [
            ("README.md", "edited with your personal introduction"),
        ],
    },
    "module-0-orientation/0-1-class-survey.md": {
        "branch": "survey",
        "provided": [
            ("README.md", "survey file — fill in all fields"),
        ],
        "student": [
            ("README.md", "completed with your account usernames, OS info, and software versions"),
        ],
    },
    "module-0-orientation/0-2-github-hello.md": {
        "branch": "github-hello",
        "provided": [
            ("README.md", "answer the questions in this file"),
            (".github/workflows/check.yml", "auto-checks your submission"),
        ],
        "student": [
            ("README.md", "edited with answers to Q1–Q4"),
        ],
    },
    "module-0-orientation/0-3-open-source-discovery.md": {
        "branch": "discovery",
        "provided": [
            ("README.md", "answer the questions in this file"),
            ("LICENSE", "MIT license"),
        ],
        "student": [
            ("README.md", "edited with answers to Q1–Q5"),
        ],
    },
    "module-1-github/1-0-github-branch.md": {
        "branch": "assignment",
        "provided": [
            ("README.md", "answer the questions in this file"),
            ("LICENSE", "MIT license"),
            (".github/workflows/check.yml", "auto-checks your submission"),
        ],
        "student": [
            ("README.md", "edited with answers to Q1–Q4"),
        ],
    },
    "module-1-github/1-1-github-desktop.md": {
        "branch": "desktop",
        "provided": [
            ("README.md", "answer the questions in this file"),
            ("clone_button.png", "reference screenshot — how to clone"),
            ("desktop_opten_this_folder.png", "reference screenshot — open folder"),
        ],
        "student": [
            ("README.md", "edited with answers to Q1–Q3"),
            ("screenshot-desktop.png", "GitHub Desktop with changes panel visible"),
        ],
    },
    "module-2-qgis/2-0-qgis-intro.md": {
        "branch": "assignment",
        "provided": [
            ("README.md", "assignment reference"),
            (".github/workflows/check_required_files.yml", "auto-checks your submitted files"),
        ],
        "student": [
            ("screencap-map.png", "layer loaded on map canvas"),
            ("screencap-attribute-table.png", "attribute table open with data"),
            ("screencap-styled.png", "custom styling applied"),
            ("screencap-layout.png", "print layout with title, map, and scale bar"),
        ],
    },
    "module-2-qgis/2-1-qgis-hurricane.md": {
        "branch": "assignment",
        "provided": [
            ("README.md", "add your reflection here"),
            ("hurricane_gis_products.png", "reference — example hurricane GIS products"),
            ("hurricane_laura_advisory_archive.png", "reference — advisory archive example"),
            ("hurricane_laura_forecast_advisories.png", "reference — forecast cone example"),
            ("hurricane_sergio_map.png", "reference — sample map layout"),
        ],
        "student": [
            ("README.md", "updated with your 4–6 sentence reflection"),
            ("map-hurricane-ida.png", "final map with title, legend, scale bar"),
            ("screencap-qgis-workspace.png", "QGIS window with styled layers visible"),
        ],
    },
    "module-2-qgis/2-2-qgis-intermediate.md": {
        "branch": "assignment",
        "provided": [
            ("README.md", "assignment reference"),
            ("LICENSE", "MIT license"),
        ],
        "student": [
            ("screencap-spatial-join.png", "joined layer with attribute table visible"),
            ("screencap-heatmap.png", "heatmap raster with color ramp"),
            ("screencap-interpolation.png", "interpolated raster with color ramp"),
        ],
    },
    "module-2-qgis/2-3-qgis-advanced.md": {
        "branch": "assignment",
        "provided": [
            ("README.md", "add your reflection here"),
            ("LICENSE", "MIT license"),
        ],
        "student": [
            ("README.md", "updated with your 4–6 sentence reflection"),
            ("screencap-piracy-hotspots.png", "heatmap over geographic context"),
            ("screencap-model.png", "Graphical Modeler with two connected steps"),
        ],
    },
    "module-2-qgis/2-4-qgis-mutant-team.md": {
        "branch": "assignment",
        "provided": [
            ("README.md", "assignment reference"),
            ("Join-Attribs-location.md", "guide — how to join by attribute"),
            ("PBF198-Secret_Mutant_Hero_Team.jpg", "reference image"),
            ("field_calculator.png", "reference — field calculator screenshot"),
            ("join by attribute.jpg", "reference — attribute join example"),
            ("join_processing.png", "reference — processing join screenshot"),
            ("sample_screenshot.png", "reference — example final map"),
        ],
        "student": [
            ("map-tucson-wards.png", "choropleth map with title, legend, scale, north arrow"),
            ("screencap-qgis.png", "QGIS workspace with styled layers"),
        ],
    },
    "module-3-python/3-0-python-pandas.md": {
        "branch": "pandas",
        "provided": [
            ("README.md", "assignment reference"),
            ("LICENSE", "MIT license"),
        ],
        "student": [
            ("lesson1.png", "Spyder with bar graph of most popular name"),
            ("lesson2.png", "Spyder with sorted table and graph"),
            ("lesson3.png", "Spyder with multi-state subplot"),
            ("lesson4.png", "Spyder with last 5 DataFrame rows"),
            ("lesson5.png", "Spyder with merged DataFrame (no row index)"),
        ],
    },
    "module-3-python/3-1-python-geopandas-intro.md": {
        "branch": "geopandas",
        "provided": [
            ("README.md", "assignment reference"),
            ("spyder_desktop.py", "starter script — reference for Spyder setup"),
            ("required_files.txt", "list of expected deliverables"),
            ("launch_spyder.png", "reference — how to launch Spyder"),
            ("local_scaling.png", "reference — scaling settings"),
            ("shared_directory.png", "reference — shared directory setup"),
            ("software-setup-win.md", "Windows-specific setup notes"),
        ],
        "student": [
            ("screencap-workspace-gdf.png", "GeoDataFrame in Variable Explorer"),
            ("screencap-gdf-dist.png", "distance values displayed (include .png extension)"),
            ("screencap-gdf-centroids.png", "centroid points plotted"),
            ("screencap-gdf-buffered-centroid.png", "buffered centroid circles plotted"),
        ],
    },
    "module-3-python/3-2-python-geopandas-join.md": {
        "branch": "geopandas-join",
        "provided": [
            ("README.md", "assignment reference"),
            ("LICENSE", "MIT license"),
            ("software-setup-win.md", "Windows-specific setup notes"),
        ],
        "student": [
            ("spatial_join.py", "complete script performing all 6 steps"),
            ("spatial_join.png", "Spyder screenshot with final choropleth map"),
        ],
    },
    "module-3-python/3-3-python-rasterio-intro.md": {
        "branch": "rasterio",
        "provided": [
            ("README.md", "answer the questions in this file"),
        ],
        "student": [
            ("README.md", "updated with answers to Q1–Q10"),
            ("landsat.py", "complete script with calc_ndwi(), custom viz, and reprojection"),
            ("screencap_mndwi.png", "mNDWI result plotted"),
            ("screencap_ndvi_difference.png", "custom colormap NDVI difference with colorbar"),
        ],
    },
    "module-3-python/3-4-jupyter-notebooks-intro.md": {
        "branch": "assignment",
        "provided": [
            ("README.md", "assignment reference"),
            ("hello.ipynb", "introductory notebook — run all cells"),
            ("California Housing.ipynb", "housing choropleth notebook — run all cells"),
            ("airports.ipynb", "airports notebook — reference"),
            ("streetlights-assignment.ipynb", "streetlights spatial join notebook — run all cells"),
            ("data/", "sample datasets for the provided notebooks"),
        ],
        "student": [
            ("wards-barricades.ipynb", "your spatial join notebook for Tucson water barricades"),
            ("screencap-hello.png", "hello.ipynb with all cells run"),
            ("screencap-california-housing.png", "choropleth map from California Housing notebook"),
            ("screencap-streetlights.png", "choropleth map from streetlights notebook"),
            ("screencap-wards.png", "final choropleth of barricades by ward"),
        ],
    },
    "module-4-docker/4-0-docker-intro.md": {
        "branch": "solution",
        "provided": [
            ("README.md", "assignment reference"),
            ("docker-installation.md", "installation help and tips"),
            ("LICENSE", "MIT license"),
        ],
        "student": [
            ("answers.txt", "answers to all 10 questions"),
            ("screencap-volume-inspect.png", "terminal showing docker volume inspect output"),
        ],
    },
    "module-5-postgis/5-0-postgis-docker-setup.md": {
        "branch": "solution",
        "provided": [
            ("README.md", "assignment reference"),
            ("screenshot_pgadmin_create_server.png", "guide — PgAdmin 'Create Server' dialog"),
            ("screenshot_pgadmin_connection_1.png", "guide — connection details page 1"),
            ("screenshot_pgadmin_connection_2.png", "guide — connection details page 2"),
            ("screenshot_pgadmin_connected.png", "guide — successful connection example"),
        ],
        "student": [
            ("data_dir.png", "Explorer/Finder showing postgres_data/data folder contents"),
            ("screenshot_connection.png", "PgAdmin showing active connection"),
            ("screenshot_table.png", "PgAdmin showing test table persisted after restart"),
        ],
    },
    "module-5-postgis/5-1-postgis-intro.md": {
        "branch": "postgis",
        "provided": [
            ("README.md", "assignment reference"),
            ("CHEAT.md", "PostGIS SQL cheat sheet — use this!"),
            ("installing.md", "environment setup notes"),
            ("Dockerfile", "container setup reference"),
            ("scripts/populate_nyc.sh", "helper script for NYC data import"),
            ("screenshots/", "19 reference screenshots for the workshop steps"),
        ],
        "student": [
            ("answers.md", "answers to all 19 spatial SQL questions"),
        ],
    },
    "module-6-geoserver/6-0-docker-compose-postgis-geoserver.md": {
        "branch": "compose",
        "provided": [
            ("README.md", "assignment reference"),
            ("docker-compose.yml", "starting compose config — edit the volume paths"),
            ("Dockerfile", "container reference"),
            ("populate.sh", "helper script"),
        ],
        "student": [
            ("docker-compose.yml", "edited with your local volume paths"),
            ("compose_screenshot.png", "terminal showing docker compose up with both containers"),
        ],
    },
    "module-6-geoserver/6-1-geoserver-intro.md": {
        "branch": "geoserver",
        "provided": [
            ("README.md", "answer the questions in this file"),
            ("docker-notes.md", "Docker setup reference"),
            ("install.md", "GeoServer installation notes"),
            ("screenshots/", "40+ reference screenshots guiding you through the GeoServer UI"),
        ],
        "student": [
            ("answers.md", "answers to Q1–Q12"),
            ("screencap-archsites.png", "Layer Preview with custom triangle symbology"),
            ("screencap-layergroup.png", "Layer Preview with sfdem as 3rd layer"),
        ],
    },
    "module-6-geoserver/6-2-postgis-osm-geoserver.md": {
        "branch": "osm",
        "provided": [
            ("README.md", "assignment reference"),
            ("required_files.txt", "list of expected deliverables"),
            ("screenshots/", "step-by-step reference screenshots for GeoServer configuration"),
        ],
        "student": [
            ("landuse.sld", "SLD style file for the landuse layer"),
            ("roads.sld", "SLD style file for the roads layer"),
            ("pois.sld", "SLD style file for the pois layer"),
            ("geoserver_layer_group_preview.png", "OpenLayers preview zoomed into Tucson"),
            ("qgis_layer_group_preview.png", "QGIS view of the OSM Layer Group via WMS"),
        ],
    },
    "module-7-leaflet/7-0-leaflet-intro.md": {
        "branch": "leaflet",
        "provided": [
            ("README.md", "assignment reference"),
            ("getting-started.html", "starter Leaflet map centered on Hawaii — you will move it"),
            ("Dockerfile", "nginx container setup — you will modify this"),
            ("INITIALIZING.md", "setup help if prerequisites are not met"),
        ],
        "student": [
            ("screenshot-getting-started.png", "browser showing your customized map location"),
            ("geoserver.html", "Leaflet map with GeoServer WMS layer overlaid"),
            ("docker-compose.yml", "three-service stack (postgis + geoserver + leaflet)"),
            ("Dockerfile", "updated to copy geoserver.html into the nginx image"),
            ("docker-compose-geoserver-screenshot.png", "browser showing WMS layer via Docker Compose"),
        ],
    },
}


def build_repo_section(info):
    branch = info["branch"]
    provided = info["provided"]
    student = info["student"]

    lines = []
    lines.append("## Repository Contents")
    lines.append("")
    lines.append("**Provided in the template when you accept the assignment:**")
    lines.append("")
    lines.append("```")

    # Find max filename length for alignment
    max_len = max(len(f) for f, _ in provided) if provided else 0

    for i, (fname, desc) in enumerate(provided):
        prefix = "└──" if i == len(provided) - 1 else "├──"
        pad = " " * (max_len - len(fname) + 2)
        lines.append(f"    {prefix} {fname}{pad}← {desc}")

    lines.append("```")
    lines.append("")
    lines.append(f"**Files you create/modify on your `{branch}` branch:**")
    lines.append("")
    lines.append("```")

    max_len_s = max(len(f) for f, _ in student) if student else 0

    for i, (fname, desc) in enumerate(student):
        prefix = "└──" if i == len(student) - 1 else "├──"
        pad = " " * (max_len_s - len(fname) + 2)
        lines.append(f"    {prefix} {fname}{pad}← {desc}")

    lines.append("```")
    lines.append("")

    return "\n".join(lines)


def process_file(rel_path, info):
    full_path = os.path.join(BASE, rel_path)
    if not os.path.exists(full_path):
        print(f"  SKIP (not found): {rel_path}")
        return

    with open(full_path, "r", encoding="utf-8") as f:
        content = f.read()

    repo_section = build_repo_section(info)

    # Pattern to replace existing "Required Files" OR "Repository Contents" section
    existing_pattern = re.compile(
        r'## (?:Required Files|Repository Contents)[^\n]*\n.*?(?=\n---\n\n## |\n## |\Z)',
        re.DOTALL
    )
    if existing_pattern.search(content):
        content = existing_pattern.sub(repo_section.rstrip(), content)
        # Ensure there's a --- separator before ## Submission if missing
        if '\n```\n## Submission' in content:
            content = content.replace('\n```\n## Submission', '\n```\n\n---\n\n## Submission')
    else:
        # Insert before "## Submission"
        sub_pos = content.find('\n## Submission')
        if sub_pos != -1:
            content = content[:sub_pos] + "\n\n---\n\n" + repo_section.rstrip() + "\n\n---\n" + content[sub_pos:]
        else:
            content = content.rstrip() + "\n\n---\n\n" + repo_section.rstrip() + "\n"

    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"  OK {rel_path}")


def main():
    updated = 0
    for rel_path, info in ASSIGNMENTS.items():
        process_file(rel_path, info)
        updated += 1
    print(f"\nDone -- {updated} files updated.")


if __name__ == "__main__":
    main()
