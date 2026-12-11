"""
Configuration file for the Sphinx documentation builder.
"""

import os
import sys
from pathlib import Path

import django

# Make the project importable and load its Django settings, so that autodoc
# can import the models, views and URLs documented in the "api" page.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'oc_lettings_site.settings')
django.setup()

# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Orange County Lettings'
copyright = '2024, Matthieu KOUASSI'
author = 'Matthieu KOUASSI'
release = '1.0.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
  'sphinx.ext.autodoc',  # documentation generated from the docstrings
  'sphinx.ext.viewcode',  # links to the highlighted source code
  'sphinx.ext.napoleon',  # supports the Google style ("Args:", "Returns:")
]

autodoc_member_order = 'bysource'
language = 'fr'

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_rtd_theme'
master_doc = "index"
