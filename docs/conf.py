# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# import os

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Doce-ASA'
copyright = '2026, Jean Pontes'
author = 'Jean Pontes'
release = '2026'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "myst_parser",
    "sphinxcontrib.mermaid",
    "sphinx_design",         # Abas, cards, grids, botões e badges
    "sphinx_copybutton",     # Botão de copiar nos blocos de código
    "sphinx_togglebutton",   # Blocos de código/texto retráteis
    "sphinxcontrib.youtube", # para não inflar o repositorio com videos
]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

language = 'pt_BR'

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_book_theme'
html_static_path = ['_static']
html_js_files = ['custom.js']
html_title = html_short_title = project

# Personalização avançada do Sphinx Book Theme
html_theme_options = {
    "show_toc_level": 2,
    "navigation_with_keys": True,
    "use_download_button": True,
    "use_fullscreen_button": True,
    "home_page_in_toc": False,
    "repository_url": "https://github.com/jeanpontes78/doce-asa/",
    "use_repository_button": True,   # Exibe o ícone do GitHub no topo
    "use_issues_button": False,      # Desative se não usa Issues públicas
    "use_edit_page_button": False,   # Desative se leitores externos não puderem editar
}

# Remove o prompt $ ou >>> ao copiar códigos
copybutton_prompt_text = r">>> |\$ "
copybutton_prompt_is_regexp = True

# -- MyST Parser configuration -----------------------------------------------
myst_fence_as_directive = ["mermaid"]
myst_enable_extensions = [
    "alert",
    "amsmath",
    "attrs_inline",
    "colon_fence",
    "deflist",
    "dollarmath",
    "fieldlist",
    "gfm_autolink",
    "html_admonition",
    "html_image",
    # "linkify",
    "replacements",
    "smartquotes",
    "strikethrough",
    "substitution",
    "tasklist",
]