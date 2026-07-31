.. _settings plugins:

============
``plugins:``
============

.. attention::

   The ``enabled_plugins:`` section in Nashm Search's settings no longer exists.
   There is no longer a distinction between built-in and external plugin, all
   plugins are registered via the settings in the ``plugins:`` section.

.. sidebar:: Further reading ..

   - :ref:`plugins admin`
   - :ref:`dev plugin`

In Nashm Search, plugins can be registered in the :py:obj:`PluginStore
<nashmsearch.plugins.PluginStorage>` via a fully qualified class name.

A configuration (:py:obj:`PluginCfg <nashmsearch.plugins.PluginCfg>`) can be
transferred to the plugin, e.g. to activate it by default / *opt-in* or
*opt-out* from user's point of view.

Please note that some plugins, such as the :ref:`hostnames plugin` plugin,
require further configuration before they can be made available for selection.

By default the :ref:`settings built in plugins` are loaded.  To change the list
of plugins to be loaded, the value for ``plugins:`` in
``/etc/nashmsearch/settings.yml`` must be overwritten.

Following is an example that uses :ref:`settings use_default_settings` and only
two plugins are registered: the calculator can be activated by the user and the
unit converter is active by default.


.. code:: yaml

    use_default_settings: true

    plugins:

      nashmsearch.plugins.calculator.SXNGPlugin:
        active: false

      nashmsearch.plugins.unit_converter.SXNGPlugin:
        active: true

To prevent any plugins from loading, the following setting can be used:

.. code:: yaml

    use_default_settings: true

    plugins: {}


.. _settings built in plugins:

built-in plugins
================

The built-in plugins are all located in the namespace `nashmsearch.plugins`.

.. code:: yaml

    plugins:

      nashmsearch.plugins.calculator.SXNGPlugin:
        active: true

      nashmsearch.plugins.infinite_scroll.SXNGPlugin:
        active: false

      nashmsearch.plugins.hash_plugin.SXNGPlugin:
        active: true

      nashmsearch.plugins.self_info.SXNGPlugin:
        active: true

      nashmsearch.plugins.tracker_url_remover.SXNGPlugin:
        active: true

      nashmsearch.plugins.unit_converter.SXNGPlugin:
        active: true

      nashmsearch.plugins.ahmia_filter.SXNGPlugin:
        active: true

      nashmsearch.plugins.hostnames.SXNGPlugin:
        active: true

      nashmsearch.plugins.oa_doi_rewrite.SXNGPlugin:
        active: false

      nashmsearch.plugins.tor_check.SXNGPlugin:
        active: false


.. _settings external_plugins:

external plugins
================

Nashm Search supports :ref:`external plugins <dev plugin>` / there is no need to
install one, Nashm Search runs out of the box.

`Only show green hosted results`_:
  Nashm Search plugin to check if a domain is part of the Green WEB.

`Nashm Search BM25 Reranker`_:
  Nashm Search plugin that reranks search results using BM25 text relevance scoring
  to improve search quality.

.. _Only show green hosted results:
    https://github.com/return42/tgwf-nashmsearch-plugins/

.. _Nashm Search BM25 Reranker:
    https://github.com/Oaklight/nashmsearch-bm25-reranker
