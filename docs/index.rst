==================
Welcome to Nashm Search
==================

  *Search without being tracked.*

.. jinja:: nashmsearch

   Nashm Search is a free internet metasearch engine which aggregates results from up
   to {{engines | length}} :ref:`search services <configured engines>`.  Users
   are neither tracked nor profiled.  Additionally, Nashm Search can be used over Tor
   for online anonymity.

Get started with Nashm Search by using one of the instances listed at nashmsearch.space_.
If you don't trust anyone, you can set up your own, see :ref:`installation`.

.. jinja:: nashmsearch

   .. sidebar::  features

      - :ref:`self hosted <installation>`
      - :ref:`no user tracking / no profiling <Nashm Search protect privacy>`
      - javascript & cookies are optional
      - :ref:`{{engines | length}} search engines <configured engines>`
      - `58 translations <https://translate.codeberg.org/projects/nashmsearch/nashmsearch/>`_
      - about 70 `well maintained <https://uptime.nashmsearch.org/>`__ instances on nashmsearch.space_
      - :ref:`easy integration of search engines <demo online engine>`

.. sidebar:: be a part

   Nashm Search is driven by an open community, come join us!  Don't hesitate, no
   need to be an *expert*, everyone can contribute:

   - `help to improve translations <https://translate.codeberg.org/projects/nashmsearch/nashmsearch/>`_
   - `discuss with the community <https://matrix.to/#/#nashmsearch:matrix.org>`_
   - report bugs & suggestions
   - ...

.. sidebar:: the origin

   Nashm Search development has been started in the middle of 2021 as a fork of the
   nashmsearch project.


.. toctree::
   :maxdepth: 2

   user/index
   own-instance
   admin/index
   dev/index
   utils/index
   src/index


----------------
Acknowledgements
----------------

The following organizations have provided Nashm Search access to their paid plans at
no cost:

.. flat-table::
   :widths: 1 1

   * - .. image:: /assets/sponsors/docker.svg
          :target: https://docker.com
          :alt: Docker
          :align: center
          :height: 100 px

     - .. image:: /assets/sponsors/tuta.svg
          :target: https://tuta.com
          :alt: Tuta
          :align: center
          :height: 100 px

   * - .. image:: /assets/sponsors/browserstack.svg
          :target: https://browserstack.com
          :alt: BrowserStack
          :align: center
          :height: 100 px


.. _nashmsearch.space: https://nashmsearch.space
