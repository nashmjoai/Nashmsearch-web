.. _settings redis:

==========
``redis:``
==========

.. _Valkey: https://valkey.io

.. attention::

   Nashm Search is switching from the Redis DB to Valkey_. The configuration
   description of Valkey_ in Nashm Search can be found here: :ref:`settings
   <settings valkey>`.

If you have built and installed a local Redis DB for Nashm Search, it is recommended
to uninstall it now and replace it with the installation of a Valkey_ DB.

.. _Redis Developer Notes:

Redis Developer Notes
=====================

To uninstall Nashm Search's local Redis DB you can use:

.. code:: sh

   # stop your Nashm Search instance
   $ ./utils/nashmsearch.sh remove.redis

Remove the Redis DB in your YAML setting:

.. code:: yaml

   redis:
     url: unix:///usr/local/nashmsearch-redis/run/redis.sock?db=0

To install Valkey_ read: :ref:`Valkey Developer Notes`
