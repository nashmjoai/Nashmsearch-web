.. _nashmsearch.search:

======
Search
======

.. autoclass:: nashmsearch.search.models.EngineRef
  :members:

.. autoclass:: nashmsearch.search.models.SearchQuery
  :members:

.. autoclass:: nashmsearch.search.Search

  .. attribute:: search_query
    :type: nashmsearch.search.SearchQuery

  .. attribute:: result_container
    :type: nashmsearch.results.ResultContainer

  .. automethod:: search() -> nashmsearch.results.ResultContainer

.. autoclass:: nashmsearch.search.SearchWithPlugins
  :members:

  .. attribute:: search_query
    :type: nashmsearch.search.SearchQuery

  .. attribute:: result_container
    :type: nashmsearch.results.ResultContainer

  .. attribute:: ordered_plugin_list
    :type: typing.List

  .. attribute:: request
    :type: flask.request

  .. automethod:: search() -> nashmsearch.results.ResultContainer
