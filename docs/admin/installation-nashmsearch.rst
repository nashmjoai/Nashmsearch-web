.. _installation basic:

=========================
Step by step installation
=========================

In this section we show the setup of a Nashm Search instance that will be installed
by the :ref:`installation scripts`.

.. _install packages:

Install packages
================

.. kernel-include:: $DOCS_BUILD/includes/nashmsearch.rst
   :start-after: START distro-packages
   :end-before: END distro-packages

.. hint::

   This installs also the packages needed by :ref:`nashmsearch uwsgi`

.. _create nashmsearch user:

Create user
===========

.. kernel-include:: $DOCS_BUILD/includes/nashmsearch.rst
   :start-after: START create user
   :end-before: END create user

.. _nashmsearch-src:

Install Nashm Search & dependencies
==============================

Start a interactive shell from new created user and clone Nashm Search:

.. kernel-include:: $DOCS_BUILD/includes/nashmsearch.rst
   :start-after: START clone nashmsearch
   :end-before: END clone nashmsearch

In the same shell create *virtualenv*:

.. kernel-include:: $DOCS_BUILD/includes/nashmsearch.rst
   :start-after: START create virtualenv
   :end-before: END create virtualenv

To install Nashm Search's dependencies, exit the Nashm Search *bash* session you opened above
and start a new one.  Before installing, check if your *virtualenv* was sourced
from the login (*~/.profile*):

.. kernel-include:: $DOCS_BUILD/includes/nashmsearch.rst
   :start-after: START manage.sh update_packages
   :end-before: END manage.sh update_packages

.. tip::

   Open a second terminal for the configuration tasks and leave the ``(nashmsearch)$``
   terminal open for the tasks below.


.. _use_default_settings.yml:

Configuration
=============

.. sidebar:: ``use_default_settings: True``

   - :ref:`settings.yml`
   - :ref:`settings location`
   - :ref:`settings use_default_settings`
   - :origin:`/etc/nashmsearch/settings.yml <utils/templates/etc/nashmsearch/settings.yml>`

To create a initial ``/etc/nashmsearch/settings.yml`` we recommend to start with a
copy of the file :origin:`utils/templates/etc/nashmsearch/settings.yml`.  This setup
:ref:`use default settings <settings use_default_settings>` from
:origin:`nashmsearch/settings.yml` and is shown in the tab *"Use default settings"*
below. This setup:

- enables :ref:`limiter <limiter>` to protect against bots
- enables :ref:`image proxy <image_proxy>` for better privacy

Modify the ``/etc/nashmsearch/settings.yml`` to your needs:

.. tabs::

  .. group-tab:: Use default settings

     .. literalinclude:: ../../utils/templates/etc/nashmsearch/settings.yml
        :language: yaml
        :end-before: # preferences:

     To see the entire file jump to :origin:`utils/templates/etc/nashmsearch/settings.yml`

  .. group-tab:: nashmsearch/settings.yml

     .. literalinclude:: ../../nashmsearch/settings.yml
        :language: yaml
        :end-before: # hostnames:

     To see the entire file jump to :origin:`nashmsearch/settings.yml`

For a *minimal setup* you need to set ``server:secret_key``.

.. kernel-include:: $DOCS_BUILD/includes/nashmsearch.rst
   :start-after: START nashmsearch config
   :end-before: END nashmsearch config


Check
=====

To check your Nashm Search setup, optional enable debugging and start the *webapp*.
Nashm Search looks at the exported environment ``$SEARXNG_SETTINGS_PATH`` for a
configuration file.

.. kernel-include:: $DOCS_BUILD/includes/nashmsearch.rst
   :start-after: START check nashmsearch installation
   :end-before: END check nashmsearch installation

If everything works fine, hit ``[CTRL-C]`` to stop the *webapp* and disable the
debug option in ``settings.yml``. You can now exit Nashm Search user bash session (enter exit
command twice).  At this point Nashm Search is not demonized; uwsgi allows this.
