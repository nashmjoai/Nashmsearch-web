.. _architecture:

============
Architecture
============

.. sidebar:: Further reading

   - Reverse Proxy: :ref:`Apache <apache nashmsearch site>` & :ref:`nginx <nginx
     nashmsearch site>`
   - uWSGI: :ref:`nashmsearch uwsgi`
   - Nashm Search: :ref:`installation basic`

Herein you will find some hints and suggestions about typical architectures of
Nashm Search infrastructures.

.. _architecture uWSGI:

uWSGI Setup
===========

We start with a *reference* setup for public Nashm Search instances which can be build
up and maintained by the scripts from our :ref:`toolboxing`.

.. _arch public:

.. kernel-figure:: arch_public.dot
   :alt: arch_public.dot

   Reference architecture of a public Nashm Search setup.

The reference installation activates ``server.limiter`` and
``server.image_proxy`` (:origin:`/etc/nashmsearch/settings.yml
<utils/templates/etc/nashmsearch/settings.yml>`)

.. literalinclude:: ../../utils/templates/etc/nashmsearch/settings.yml
   :language: yaml
   :end-before: # preferences:
