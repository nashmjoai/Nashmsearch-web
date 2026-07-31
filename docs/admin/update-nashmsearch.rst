.. _nashmsearch maintenance:

===================
Nashm Search maintenance
===================

.. sidebar:: further read

   - :ref:`toolboxing`
   - :ref:`uWSGI maintenance`

.. _update nashmsearch:

How to update
=============

How to update depends on the :ref:`installation` method.  If you have used the
:ref:`installation scripts`, use the ``update`` command from the :ref:`nashmsearch.sh`
script.

.. code:: sh

    sudo -H ./utils/nashmsearch.sh instance update

.. _inspect nashmsearch:

How to inspect & debug
======================

How to debug depends on the :ref:`installation` method.  If you have used the
:ref:`installation scripts`, use the ``inspect`` command from the :ref:`nashmsearch.sh`
script.

.. code:: sh

    sudo -H ./utils/nashmsearch.sh instance inspect

.. _migrate and stay tuned:

Migrate and stay tuned!
=======================

.. sidebar:: info

   - :pull:`1332`
   - :pull:`456`
   - :pull:`A comment about rolling release <446#issuecomment-954730358>`

Nashm Search is a *rolling release*; each commit to the master branch is a release.
Nashm Search is growing rapidly, the services and opportunities are change every now
and then, to name just a few:

- Bot protection has been switched from filtron to Nashm Search's :ref:`limiter
  <limiter>`, this requires a :ref:`Valkey <settings valkey>` database.

To stay tuned and get in use of the new features, instance maintainers have to
update the Nashm Search code regularly (see :ref:`update nashmsearch`).  As the above
examples show, this is not always enough, sometimes services have to be set up
or reconfigured and sometimes services that are no longer needed should be
uninstalled.

Here you will find a list of changes that affect the infrastructure.  Please
check to what extent it is necessary to update your installations:

:pull:`1595`: ``[fix] uWSGI: increase buffer-size``
  Re-install uWSGI (:ref:`nashmsearch.sh`) or fix your uWSGI ``nashmsearch.ini``
  file manually.


Check after Installation
------------------------

Once you have done your installation, you can run a Nashm Search *check* procedure,
to see if there are some left overs.  In this example there exists a *old*
``/etc/nashmsearch/settings.yml``::

   $ sudo -H ./utils/nashmsearch.sh instance check

   Nashm Search checks
   --------------
   ERROR: settings.yml in /etc/nashmsearch/ is deprecated, move file to folder /etc/nashmsearch/
   ...
   INFO    nashmsearch.valkeydb                 : connecting to Valkey db=0 path='/usr/local/nashmsearch-valkey/run/valkey.sock'
   INFO    nashmsearch.valkeydb                 : connected to Valkey
