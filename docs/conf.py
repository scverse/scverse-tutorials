# Configuration file for the Sphinx documentation builder.
# `scverse_doc` sets the theme and shared defaults, see https://scverse-doc.readthedocs.io
# For the full list of options, see https://www.sphinx-doc.org/page/usage/configuration.html

from datetime import datetime
from importlib.metadata import metadata

from scverse_doc.config import DEFAULTS
from scverse_doc.registry import intersphinx

# NOTE: If you installed your project in editable mode, this might be stale.
#       If this is the case, reinstall it to refresh the metadata
info = metadata("scverse-tutorials")
project = info["Name"]
author = info["Author"]
copyright = f"{datetime.now():%Y}, {author}."
version = release = info["Version"]
urls = dict(pu.split(", ") for pu in info.get_all("Project-URL"))
source_repository = urls["Source"]

extensions = [
    "scverse_doc",
    "sphinx_issues",
    "sphinxcontrib.bibtex",
    "IPython.sphinxext.ipython_console_highlighting",
]

bibtex_bibfiles = ["references.bib"]
exclude_patterns = [*DEFAULTS.exclude_patterns, ".jupyter_cache"]

# `intersphinx()` already maps python, numpy, scipy and the core packages (anndata, scanpy, rapids-singlecell, …)
intersphinx_mapping = intersphinx() | {
    "fast-array-utils": ("https://fast-array-utils.scverse.org/en/stable/", None),
    "dask": ("https://docs.dask.org/en/stable/", None),
}

html_static_path = ["_static"]
html_css_files = ["css/custom.css"]
