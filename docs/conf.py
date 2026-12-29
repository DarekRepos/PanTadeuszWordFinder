"""Sphinx configuration for PTWordFinder."""

import sys
from pathlib import Path

# Test examples against this checkout, even if another version is installed.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

project = "PTWordFinder"
author = "DarekRepos"
add_module_names = False
extensions = ["sphinx.ext.doctest"]
exclude_patterns = ["_build"]

html_theme = "furo"
html_title = project
# Keep search usable over file://, where browsers block page previews.
html_show_search_summary = False
html_static_path = ["_static"]
html_css_files = ["guide.css"]
html_theme_options = {
    "light_css_variables": {
        "color-brand-primary": "#146354",
        "color-brand-content": "#106754",
    },
    "dark_css_variables": {
        "color-brand-primary": "#87d9c0",
        "color-brand-content": "#87d9c0",
    },
    "source_repository": "https://github.com/DarekRepos/PanTadeuszWordFinder/",
    "source_branch": "master",
    "source_directory": "docs/",
}
