project = "Grizzly-Docs"
copyright = "2019, Dalton Smith"
author = "Dalton Smith"

release = "1.0"

extensions = ["myst_parser"]

source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

exclude_patterns = [
    "_build",
    ".venv",
    "README.md",
    "Thumbs.db",
    ".DS_Store",
]

html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]
html_css_files = ["custom.css"]

html_theme_options = {
    "logo_only": False,
    "prev_next_buttons_location": "bottom",
    "style_external_links": True,
    "collapse_navigation": False,
    "sticky_navigation": True,
    "navigation_depth": 4,
    "includehidden": True,
    "titles_only": False,
}

html_context = {
    "display_github": True,
    "github_user": "YCSRobotics",
    "github_repo": "grizzly-docs",
    "github_version": "modernization-2027",
    "conf_py_path": "/docs/",
}

html_show_sourcelink = True
html_show_sphinx = True
html_last_updated_fmt = "%B %d, %Y"
