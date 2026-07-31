# SPDX-License-Identifier: AGPL-3.0-or-later

import os
from pathlib import Path

from nashmsearch import get_setting
from nashmsearch.version import VERSION_STRING, GIT_URL, GIT_BRANCH

# Project --------------------------------------------------------------

project = 'Nashm Search'
copyright = 'Nashm Search team'
author = 'Nashm Search team'
release, version = VERSION_STRING, VERSION_STRING
SEARXNG_URL = get_setting('server.base_url') or 'https://example.org/nashmsearch'
ISSUE_URL = get_setting('brand.issue_url')
DOCS_URL = get_setting('brand.docs_url')
PUBLIC_INSTANCES = get_setting('brand.public_instances')
PRIVACYPOLICY_URL = get_setting('general.privacypolicy_url')
CONTACT_URL = get_setting('general.contact_url')
WIKI_URL = get_setting('brand.wiki_url')

SOURCEDIR = Path(__file__).parent.parent / "nashmsearch"
os.environ['SOURCEDIR'] = str(SOURCEDIR)

# hint: sphinx.ext.viewcode won't highlight when 'highlight_language' [1] is set
#       to string 'none' [2]
#
# [1] https://www.sphinx-doc.org/en/master/usage/extensions/viewcode.html
# [2] https://www.sphinx-doc.org/en/master/usage/configuration.html#confval-highlight_language

highlight_language = 'default'

# General --------------------------------------------------------------

master_doc = "index"
source_suffix = '.rst'
numfig = True

exclude_patterns = ['build-templates/*.rst', 'user/*.md']

import nashmsearch.engines
import nashmsearch.plugins
import nashmsearch.webutils

# import nashmsearch.webapp is needed to init the engines & plugins, to init a
# (empty) secret_key is needed.
nashmsearch.settings['server']['secret_key'] = ''
import nashmsearch.webapp

nashmsearch.engines.load_engines(nashmsearch.settings['engines'])

jinja_contexts = {
    'nashmsearch': {
        'engines': nashmsearch.engines.engines,
        'plugins': nashmsearch.plugins.STORAGE,
        'version': {
            'node': os.getenv('NODE_MINIMUM_VERSION')
        },
        'enabled_engine_count': sum(not x.disabled for x in nashmsearch.engines.engines.values()),
        'categories': nashmsearch.engines.categories,
        'categories_as_tabs': {c: nashmsearch.engines.categories[c] for c in nashmsearch.settings['categories_as_tabs']},
    },
}
jinja_filters = {
    'group_engines_in_tab': nashmsearch.webutils.group_engines_in_tab,
}

# Let the Jinja template in configured_engines.rst access documented_modules
# to automatically link documentation for modules if it exists.
def setup(app):
    ENGINES_DOCNAME = 'user/configured_engines'

    def before_read_docs(app, env, docnames):
        assert ENGINES_DOCNAME in docnames
        docnames.remove(ENGINES_DOCNAME)
        docnames.append(ENGINES_DOCNAME)
        # configured_engines must come last so that sphinx already has
        # discovered the python module documentations

    def source_read(app, docname, source):
        if docname == ENGINES_DOCNAME:
            jinja_contexts['nashmsearch']['documented_modules'] = app.env.domains['py'].modules

    app.connect('env-before-read-docs', before_read_docs)
    app.connect('source-read', source_read)

# usage::   lorem :patch:`f373169` ipsum
extlinks = {}

# upstream links
extlinks['wiki'] = ('https://github.com/nashmsearch/nashmsearch/wiki/%s', ' %s')
extlinks['pull'] = ('https://github.com/nashmsearch/nashmsearch/pull/%s', 'PR %s')
extlinks['pull-nashmsearch'] = ('https://github.com/nashmsearch/nashmsearch/pull/%s', 'PR %s')

# links to custom brand
extlinks['origin'] = (GIT_URL + '/blob/' + GIT_BRANCH + '/%s', 'git://%s')
extlinks['patch'] = (GIT_URL + '/commit/%s', '#%s')
extlinks['docs'] = (DOCS_URL + '/%s', 'docs: %s')
extlinks['man'] = ('https://manpages.debian.org/jump?q=%s', '%s')
#extlinks['role'] = (
#    'https://www.sphinx-doc.org/en/master/usage/restructuredtext/roles.html#role-%s', '')
extlinks['duref'] = (
    'https://docutils.sourceforge.io/docs/ref/rst/restructuredtext.html#%s', '%s')
extlinks['durole'] = (
    'https://docutils.sourceforge.io/docs/ref/rst/roles.html#%s', '%s')
extlinks['dudir'] =  (
    'https://docutils.sourceforge.io/docs/ref/rst/directives.html#%s', '%s')
extlinks['ctan'] =  (
    'https://ctan.org/pkg/%s', 'CTAN: %s')

extensions = [
    'sphinx.ext.imgmath',
    'sphinx.ext.extlinks',
    'sphinx.ext.viewcode',
    "sphinx.ext.autodoc",
    "sphinx.ext.intersphinx",
    "sphinx_issues", # https://github.com/sloria/sphinx-issues/blob/master/README.rst
    "sphinx_jinja",  # https://github.com/tardyp/sphinx-jinja
    "sphinxcontrib.programoutput",  # https://github.com/NextThought/sphinxcontrib-programoutput
    'linuxdoc.kernel_include',  # Implementation of the 'kernel-include' reST-directive.
    'linuxdoc.rstFlatTable',    # Implementation of the 'flat-table' reST-directive.
    'linuxdoc.kfigure',         # Sphinx extension which implements scalable image handling.
    "sphinx_tabs.tabs", # https://github.com/djungelorm/sphinx-tabs
    'myst_parser',  # https://www.sphinx-doc.org/en/master/usage/markdown.html
    'notfound.extension',  # https://github.com/readthedocs/sphinx-notfound-page
]

# autodoc_typehints = "description"
autodoc_default_options = {
    'member-order': 'bysource',
}

myst_enable_extensions = [
  "replacements", "smartquotes"
]

suppress_warnings = ['myst.domains']

intersphinx_mapping = {
    "python": ("https://docs.python.org/3/", None),
    "babel" : ("https://babel.readthedocs.io/en/latest/", None),
    "flask": ("https://flask.palletsprojects.com/en/stable/", None),
    "flask_babel": ("https://python-babel.github.io/flask-babel/", None),
    "werkzeug": ("https://werkzeug.palletsprojects.com/en/stable/", None),
    "jinja": ("https://jinja.palletsprojects.com/en/stable/", None),
    "linuxdoc" : ("https://return42.github.io/linuxdoc/", None),
    "sphinx" : ("https://www.sphinx-doc.org/en/master/", None),
    "valkey": ('https://valkey-py.readthedocs.io/en/stable/', None),
    "pygments": ("https://pygments.org/", None),
    "lxml": ('https://lxml.de/apidoc', None),
}

issues_github_path = "nashmsearch/nashmsearch"

# HTML -----------------------------------------------------------------

html_theme = "furo"
html_theme_options = {
    # link to project source at GitHub for editing and viewing docs code
    "source_repository": "https://github.com/nashmsearch/nashmsearch/",
    "source_branch": "master",
    "source_directory": "docs/",

    # Show link to repository & nashmsearch.space in footer
    "footer_icons": [
        {
            "name": "GitHub",
            "url": "https://github.com/nashmsearch/nashmsearch/",
            "html": "&#x1F4BE;",
        },
        {
            "name": "nashmsearch.space",
            "url": "https://nashmsearch.space/",
            "html": "&#x1F310;",
        },
    ],
}

html_sidebars = {
    "**": [
        "sidebar/scroll-start.html",
        "sidebar/brand.html",
        "sidebar/search.html",
        "sidebar/navigation.html",
        "sidebar/ethical-ads.html",
        "sidebar/scroll-end.html",
    ]
}

html_static_path = ['_static']

html_css_files = [
    'nashmsearch.css',
]

# https://nashmsearch.github.io/nashmsearch --> '/nashmsearch/'
# https://docs.nashmsearch.org --> '/'
notfound_urls_prefix = '/'

# sphinx.ext.imgmath setup
html_math_renderer = 'imgmath'
imgmath_image_format = 'svg'
imgmath_font_size = 14
# sphinx.ext.imgmath setup END

html_show_sphinx = False
html_logo = "../client/simple/src/brand/nashmsearch-wordmark.svg"
html_title = "Nashm Search Documentation ({})".format(VERSION_STRING)
html_show_sourcelink = True
html_copy_source = True

# LaTeX ----------------------------------------------------------------

latex_documents = [
    (master_doc, "nashmsearch-{}.tex".format(VERSION_STRING), html_title, author, "manual")
]
