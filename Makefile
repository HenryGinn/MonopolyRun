PYTHON := .venv/bin/python
LATEX := lualatex
BIBER := biber

PAPER_DARK := Essay/MonopolyRun-Dark.pdf
PAPER_LIGHT := Essay/MonopolyRun-Light.pdf

.PHONY: all
all: $(PAPER_DARK) $(PAPER_LIGHT) $(MAPS)

# ----------------------------------------------------------------------
# Virtual environment
# ----------------------------------------------------------------------

.venv/bin/python:
	python3 -m venv .venv

.venv/.installed: .venv/bin/python requirements.txt
	$(PYTHON) -m pip install -r requirements.txt
	touch $@

# ----------------------------------------------------------------------
# Python-generated files
# ----------------------------------------------------------------------

STYLE_OUTPUT := Sources/style.json

SETUP_2025_STAMP := Data/2025/.setup
SETUP_2026_STAMP := Data/2026/.setup

SETUP_OUTPUT_2025 := \
	Data/2025/Places.csv \
	Data/2025/Routes.json

SETUP_OUTPUT_2026 := \
	Data/2026/Places.csv \
	Data/2026/Routes.json

ELEVATION_OUTPUT := Output/Elevation.csv

SOLUTION_2025 := \
	Output/2025/Solutions.csv \
	Output/2025/Indicators.csv \
	Output/2025/Routes.csv

SOLUTION_2026 := \
	Output/2026/Solutions.csv \
	Output/2026/Indicators.csv \
	Output/2026/Routes.csv

SOLUTION_2026_S40 := \
	Output/2026\ Stoneleigh\ 40/Solutions.csv \
	Output/2026\ Stoneleigh\ 40/Indicators.csv \
	Output/2026\ Stoneleigh\ 40/Routes.csv

PLACES_2025_OUTPUT := Output/2025/Places.tex
PLACES_2026_OUTPUT := Output/2026/Places.tex

GROUPS_2025_OUTPUT := Output/2025/Groups.tex
GROUPS_2026_OUTPUT := Output/2026/Groups.tex

GROUP_PROPORTION_2025_OUTPUT := Output/2025/GroupProportion.csv
GROUP_PROPORTION_2026_OUTPUT := Output/2026/GroupProportion.csv

ROUTES_2025_OUTPUT := \
	Output/2025/PlottingPlaces/* \
	Output/2025/PlottingRoutes/*

ROUTES_2026_OUTPUT := \
	Output/2026/PlottingPlaces/* \
	Output/2026/PlottingRoutes/*


$(STYLE_OUTPUT): Scripts/style_maker.py .venv/.installed
	cd Scripts && ../$(PYTHON) style_maker.py

Output/:
	mkdir $@

$(SETUP_2025_STAMP): Scripts/setup.py | .venv/.installed
	cd Scripts && ../$(PYTHON) setup.py "2025"
	touch $@
	cd ..

$(SETUP_2026_STAMP): Scripts/setup.py | .venv/.installed
	cd Scripts && ../$(PYTHON) setup.py "2026"
	touch $@
	cd ..

$(SETUP_2026_S40_STAMP): Scripts/setup.py | .venv/.installed
	cd Scripts && ../$(PYTHON) setup.py "2026 Stoneleigh 40"
	touch $@
	cd ..

$(SETUP_OUTPUT_2025): $(SETUP_2025_STAMP)
$(SETUP_OUTPUT_2026): $(SETUP_2026_STAMP)
$(SETUP_OUTPUT_2026_S40): $(SETUP_2026_S40_STAMP)

$(SOLUTION_2025_STAMP): Scripts/generate.py $(SETUP_OUTPUT_2025) | .venv/.installed
	echo "This can take several hours - the results are tracked by Git."
	cd Scripts && ../$(PYTHON) generate.py "2025"
	touch $@
	cd ..

$(SOLUTION_2026_STAMP): Scripts/generate.py $(SETUP_OUTPUT_2026) | .venv/.installed
	echo "This can take several hours - the results are tracked by Git."
	cd Scripts && ../$(PYTHON) generate.py "2026"
	touch $@
	cd ..

$(SOLUTION_2026_S40_STAMP): Scripts/generate.py $(SETUP_OUTPUT_2026_S40) | .venv/.installed
	echo "This can take several hours - the results are tracked by Git."
	cd Scripts && ../$(PYTHON) generate.py "2026 Stoneleigh 40"
	touch $@
	cd ..

$(SOLUTION_OUTPUT_2025): $(SOLUTION_2025_STAMP)
$(SOLUTION_OUTPUT_2026): $(SOLUTION_2026_STAMP)
$(SOLUTION_OUTPUT_2026_S40): $(SOLUTION_2026_S40_STAMP)

$(ELEVATION_OUTPUT): Scripts/output_elevation.py | Output/ .venv/.installed
	cd Scripts && ../$(PYTHON) output_elevation.py
	cd ..

$(PLACES_2025_OUTPUT): Scripts/output_places.py $(SOLUTION_OUTPUT_2025) | .venv/.installed
	cd Scripts && ../$(PYTHON) output_places.py "2025"
	cd ..

$(PLACES_2026_OUTPUT): Scripts/output_places.py $(SOLUTION_OUTPUT_2026) | .venv/.installed
	cd Scripts && ../$(PYTHON) output_places.py "2026"
	cd ..

$(PLACES_2026_S40_OUTPUT): Scripts/output_places.py $(SOLUTION_OUTPUT_2026_S40) | .venv/.installed
	cd Scripts && ../$(PYTHON) output_places.py "2026 Stoneleigh 40"
	cd ..

$(GROUPS_2025_OUTPUT): Scripts/output_groups.py $(SOLUTION_OUTPUT_2025) | .venv/.installed
	cd Scripts && ../$(PYTHON) output_groups.py "2025"
	cd ..

$(GROUPS_2026_OUTPUT): Scripts/output_groups.py $(SOLUTION_OUTPUT_2026) | .venv/.installed
	cd Scripts && ../$(PYTHON) output_groups.py "2026"
	cd ..

$(GROUPS_2026_S40_OUTPUT): Scripts/output_groups.py $(SOLUTION_OUTPUT_2026_S40) | .venv/.installed
	cd Scripts && ../$(PYTHON) output_groups.py "2026 Stoneleigh 40"
	cd ..

$(GROUP_PROPORTION_2025_OUTPUT): Scripts/output_group_proportion.py $(SOLUTION_OUTPUT_2025) | .venv/.installed
	cd Scripts && ../$(PYTHON) output_group_proportion.py "2025"
	cd ..

$(GROUP_PROPORTION_2026_OUTPUT): Scripts/output_group_proportion.py $(SOLUTION_OUTPUT_2026) | .venv/.installed
	cd Scripts && ../$(PYTHON) output_group_proportion.py "2026"
	cd ..

$(GROUP_PROPORTION_2026_S40_OUTPUT): Scripts/output_group_proportion.py $(SOLUTION_OUTPUT_2026_S40) | .venv/.installed
	cd Scripts && ../$(PYTHON) output_group_proportion.py "2026 Stoneleigh 40"
	cd ..

$(ROUTES_2025_OUTPUT): Scripts/output_routes.py $(SOLUTION_OUTPUT_2025) | .venv/.installed
	cd Scripts && ../$(PYTHON) output_routes.py "2025"
	cd ..

$(ROUTES_2026_OUTPUT): Scripts/output_routes.py $(SOLUTION_OUTPUT_2026) | .venv/.installed
	cd Scripts && ../$(PYTHON) output_routes.py "2026"
	cd ..

$(ROUTES_2026_OUTPUT): Scripts/output_routes.py $(SOLUTION_OUTPUT_2026_S40) | .venv/.installed
	cd Scripts && ../$(PYTHON) output_routes.py "2026 Stoneleigh 40"
	cd ..

MAPS_2025_STAMP := Output/2025/Maps/.generated
MAPS_2026_STAMP := Output/2026/Maps/.generated
MAPS_2026_S40_STAMP := Output/2026\ Stoneleigh\ 40/Maps/.generated

$(MAPS_2025_STAMP): Scripts/make_map.py $(STYLE_OUTPUT) $(SOLUTION_OUTPUT_2025) | .venv/.installed
	cd Scripts && ../$(PYTHON) make_map.py "2025"
	touch $@
	cd ..

$(MAPS_2026_STAMP): Scripts/make_map.py $(STYLE_OUTPUT) $(SOLUTION_OUTPUT_2026) | .venv/.installed
	cd Scripts && ../$(PYTHON) make_map.py "2026"
	touch $@
	cd ..

$(MAPS_2026_S40_STAMP): Scripts/make_map.py $(STYLE_OUTPUT) $(SOLUTION_OUTPUT_2026_S40) | .venv/.installed
	cd Scripts && ../$(PYTHON) make_map.py "2026 Stoneleigh 40"
	touch $@
	cd ..

# ----------------------------------------------------------------------
# LaTeX
# ----------------------------------------------------------------------

PYTHON_OUTPUTS := \
	$(STYLE_OUTPUT) \
	$(SOLUTION_OUTPUT_2025) \
	$(SOLUTION_OUTPUT_2026) \
	$(SOLUTION_OUTPUT_2026_S40) \
	$(ELEVATION_OUTPUT) \
	$(PLACES_2025_OUTPUT) \
	$(PLACES_2026_OUTPUT) \
	$(PLACES_2026_S40_OUTPUT) \
	$(GROUPS_2025_OUTPUT) \
	$(GROUPS_2026_OUTPUT) \
	$(GROUPS_2026_S40_OUTPUT) \
	$(GROUP_PROPORTION_2025_OUTPUT) \
	$(GROUP_PROPORTION_2026_OUTPUT) \
	$(GROUP_PROPORTION_2026_S40_OUTPUT) \
	$(ROUTES_2025_OUTPUT) \
	$(ROUTES_2026_OUTPUT) \
	$(ROUTES_2026_S40_OUTPUT)

$(PAPER_DARK): Essay/MonopolyRun-Dark.tex $(PYTHON_OUTPUTS)
	export TERM xterm
	cd Essay && latexmk \
		-lualatex \
		-synctex=0 \
		-interaction=nonstopmode \
		-shell-escape \
		MonopolyRun-Dark.tex
	mkdir -p Figures
	cd ..

$(PAPER_LIGHT): Essay/MonopolyRun-Light.tex $(PYTHON_OUTPUTS)
	export TERM xterm
	cd Essay && latexmk \
		-lualatex \
		-synctex=0 \
		-interaction=nonstopmode \
		-shell-escape \
		MonopolyRun-Light.tex
	mkdir -p Figures
	cd ..

# ----------------------------------------------------------------------
# Convenience targets
# ----------------------------------------------------------------------

# Use if LaTeX is not installed and only the use of the python tool is desired.
.PHONY: python
python: $(PYTHON_OUTPUTS)

# Use if zoomable and pannable maps are not desired.
.PHONY: pdf
pdf: $(PAPER_DARK) $(PAPER_LIGHT)

# Does not include the LaTeX output.
.PHONY: maps
maps: $(MAPS_2025_STAMP) $(MAPS_2026_STAMP) $(MAPS_2026_S40_STAMP)

