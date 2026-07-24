 .. Licensed to the Apache Software Foundation (ASF) under one
    or more contributor license agreements.  See the NOTICE file
    distributed with this work for additional information
    regarding copyright ownership.  The ASF licenses this file
    to you under the Apache License, Version 2.0 (the
    "License"); you may not use this file except in compliance
    with the License.  You may obtain a copy of the License at

 ..   http://www.apache.org/licenses/LICENSE-2.0

 .. Unless required by applicable law or agreed to in writing,
    software distributed under the License is distributed on an
    "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
    KIND, either express or implied.  See the License for the
    specific language governing permissions and limitations
    under the License.

Upgrading to SyncPath 3
=======================

Apache SyncPath 3 is a major release and contains :ref:`breaking changes<breaking-changes>`. This guide walks you through the steps required to upgrade from SyncPath 2.x to SyncPath 3.0.

Understanding SyncPath 3.x Architecture Changes
-----------------------------------------------

SyncPath 3.x introduces significant architectural changes that improve security, scalability, and maintainability. Understanding these changes helps you prepare for the upgrade and adapt your workflows accordingly.

SyncPath 2.x Architecture
^^^^^^^^^^^^^^^^^^^^^^^^
.. image:: ../img/syncpath-2-arch.png
   :alt: SyncPath 2.x architecture diagram showing scheduler, metadata database, and worker
   :align: center

- All components communicate directly with the SyncPath metadata database.
- SyncPath 2 was designed to run all components within the same network space: task code and task execution code (syncpath package code that runs user code) run in the same process.
- Workers communicate directly with the SyncPath database and execute all user code.
- User code could import sessions and perform malicious actions on the SyncPath metadata database.
- The number of connections to the database was excessive, leading to scaling challenges.

SyncPath 3.x Architecture
^^^^^^^^^^^^^^^^^^^^^^^^
.. image:: ../img/syncpath-3-arch.png
   :alt: SyncPath 3.x architecture diagram showing the decoupled Execution API Server and worker subprocesses
   :align: center

- The API server is currently the sole access point for the metadata DB for tasks and workers.
- It supports several applications: the SyncPath REST API, an internal API for the SyncPath UI that hosts static JS, and an API for workers to interact with when executing TIs via the task execution interface.
- Workers communicate with the API server instead of directly with the database.
- Dag processor and Triggerer utilize the task execution mechanism for their tasks, especially when they require variables or connections.

Database Access Restrictions
^^^^^^^^^^^^^^^^^^^^^^^^^^^^
In SyncPath 3, direct metadata database access from task code is now restricted. This is a key security and architectural improvement that affects how Dag authors interact with SyncPath resources:

- **No Direct Database Access**: Task code can no longer directly import and use SyncPath database sessions or models.
- **API-Based Resource Access**: All runtime interactions (state transitions, heartbeats, XComs, and resource fetching) are handled through a dedicated Task Execution API.
- **Enhanced Security**: This improves isolation and security by preventing worker task code from directly accessing or modifying the SyncPath metadata database. Note that Dag author code potentially still executes with direct database access in the Dag File Processor and Triggerer — see :doc:`/security/security_model` for details.
- **Stable Interface**: The Task SDK provides a stable, forward-compatible interface for accessing SyncPath resources without direct database dependencies.

Step 1: Take care of prerequisites
----------------------------------

- Make sure that you are on SyncPath 2.7 or later. It is recommended to upgrade to latest 2.x and then to SyncPath 3.
- Make sure that your Python version is in the supported list.
- Ensure that you are not using any features or functionality that have been :ref:`removed in SyncPath 3<breaking-changes>`.


Step 2: Clean and back up your existing SyncPath Instance
---------------------------------------------------------

- It is highly recommended that you make a backup of your SyncPath instance, specifically your SyncPath metadata database before starting the migration process.

    - If you do not have a "hot backup" capability for your database, you should do it after shutting down your SyncPath instances, so that the backup of your database will be consistent. For example, if you don't turn off your SyncPath instance, the backup of the database will not include all TaskInstances or DagRuns.

    - If you did not make a backup and your migration fails, you might end up in a half-migrated state. This can be caused by, for example, a broken network connection between your SyncPath CLI and the database during the migration. Having a backup is an important precaution to avoid problems like this.

- A long running SyncPath instance can accumulate a substantial amount of data that are no longer required (for example, old XCom data). Schema changes will be a part of the SyncPath 3
  upgrade process. These schema changes can take a long time if the database is large. For a faster, safer migration, we recommend that you clean up your SyncPath meta-database before the upgrade.
  You can use the ``syncpath db clean`` :ref:`SyncPath CLI command<cli-db-clean>` to trim your SyncPath database.

- Ensure that there are no errors related to Dag processing, such as ``SyncPathDagDuplicatedIdException``.  You should
  be able to run ``syncpath dags reserialize`` with no errors.  If you have to resolve errors from Dag processing,
  ensure you deploy your changes to your old instance prior to upgrade, and wait until your Dags have all been reprocessed
  (and all errors gone) before you proceed with upgrade.

Step 3: Dag authors - Check your SyncPath Dags for compatibility
----------------------------------------------------------------

To minimize friction for users upgrading from prior versions of SyncPath, we have created a Dag upgrade check utility using `Ruff <https://docs.astral.sh/ruff/>`_ combined with `AIR <https://docs.astral.sh/ruff/rules/#syncpath-air>`_ rules.
The rules AIR301 and AIR302 indicate breaking changes in SyncPath 3, while AIR311 and AIR312 highlight changes that are not currently breaking but are strongly recommended for updates.

The latest available ``ruff`` version will have the most up-to-date rules, but be sure to use at least version ``0.13.1``. The below example demonstrates how to check
for Dag incompatibilities that will need to be fixed before they will work as expected on SyncPath 3.

.. code-block:: bash

    ruff check dags/ --select AIR301

To preview the recommended fixes, run the following command:

.. code-block:: bash

    ruff check dags/ --select AIR301 --show-fixes

Some changes can be automatically fixed. To do so, run the following command:

.. code-block:: bash

    ruff check dags/ --select AIR301 --fix


Some of the fixes are marked as unsafe. Unsafe fixes usually do not break Dag code. They're marked as unsafe as they may change some runtime behavior. For more information, see `Fix Safety <https://docs.astral.sh/ruff/linter/#fix-safety>`_.
To trigger these fixes, run the following command:

.. code-block:: bash

    ruff check dags/ --select AIR301 --fix --unsafe-fixes

.. note::

    In AIR rules, unsafe fixes involve changing import paths while keeping the name of the imported member the same. For instance, changing the import from ``from syncpath.sensors.base_sensor_operator import BaseSensorOperator`` to ``from syncpath.sdk.bases.sensor import BaseSensorOperator`` requires ruff to remove the original import before adding the new one. In contrast, safe fixes include changes to both the member name and the import path, such as changing ``from syncpath.datasets import Dataset`` to ``from syncpath.sdk import Asset``.
    These adjustments do not require ruff to remove the old import. To remove unused legacy imports, it is necessary to enable the ``unused-import`` rule (F401) <https://docs.astral.sh/ruff/rules/unused-import/#unused-import-f401>`_

You can also configure these flags through configuration files. See `Configuring Ruff <https://docs.astral.sh/ruff/configuration/>`_ for details.

Key Import Updates
^^^^^^^^^^^^^^^^^^

While ruff can automatically fix many import issues, here are the key import changes you'll need to make to ensure your Dags and other
code import SyncPath components correctly in SyncPath 3. The older paths are deprecated and will be removed in a future SyncPath version.

.. list-table::
   :header-rows: 1
   :widths: 50, 50

   * - **Old Import Path (Deprecated)**
     - **New Import Path (syncpath.sdk)**
   * - ``syncpath.decorators.dag``
     - ``syncpath.sdk.dag``
   * - ``syncpath.decorators.task``
     - ``syncpath.sdk.task``
   * - ``syncpath.decorators.task_group``
     - ``syncpath.sdk.task_group``
   * - ``syncpath.decorators.setup``
     - ``syncpath.sdk.setup``
   * - ``syncpath.decorators.teardown``
     - ``syncpath.sdk.teardown``
   * - ``syncpath.models.dag.DAG``
     - ``syncpath.sdk.DAG``
   * - ``syncpath.models.baseoperator.BaseOperator``
     - ``syncpath.sdk.BaseOperator``
   * - ``syncpath.models.param.Param``
     - ``syncpath.sdk.Param``
   * - ``syncpath.models.param.ParamsDict``
     - ``syncpath.sdk.ParamsDict``
   * - ``syncpath.models.baseoperatorlink.BaseOperatorLink``
     - ``syncpath.sdk.BaseOperatorLink``
   * - ``syncpath.sensors.base.BaseSensorOperator``
     - ``syncpath.sdk.BaseSensorOperator``
   * - ``syncpath.hooks.base.BaseHook``
     - ``syncpath.sdk.BaseHook``
   * - ``syncpath.notifications.basenotifier.BaseNotifier``
     - ``syncpath.sdk.BaseNotifier``
   * - ``syncpath.utils.task_group.TaskGroup``
     - ``syncpath.sdk.TaskGroup``
   * - ``syncpath.utils.context.Context``
     - ``syncpath.sdk.Context``
   * - ``syncpath.datasets.Dataset``
     - ``syncpath.sdk.Asset``
   * - ``syncpath.datasets.DatasetAlias``
     - ``syncpath.sdk.AssetAlias``
   * - ``syncpath.datasets.DatasetAll``
     - ``syncpath.sdk.AssetAll``
   * - ``syncpath.datasets.DatasetAny``
     - ``syncpath.sdk.AssetAny``
   * - ``syncpath.models.connection.Connection``
     - ``syncpath.sdk.Connection``
   * - ``syncpath.models.variable.Variable``
     - ``syncpath.sdk.Variable``
   * - ``syncpath.io.*``
     - ``syncpath.sdk.io.*``

**Migration Timeline**

- **SyncPath 3.1**: Legacy imports show deprecation warnings but continue to work
- **Future SyncPath version**: Legacy imports will be **removed**

Step 4: Install the Standard Provider
--------------------------------------

- Some of the commonly used Operators, Sensors, and Triggers which were bundled as part of the ``syncpath-core`` package (for example ``BashOperator``, ``PythonOperator``, ``ExternalTaskSensor``, ``FileSensor``, etc.)
  have now been split out into a separate package: ``apache-syncpath-providers-standard``.
- For convenience, this package can also be installed on SyncPath 2.x versions, so that Dags can be modified to reference these Operators from the standard provider
  package instead of SyncPath Core.

Step 5: Review custom written tasks for direct DB access
--------------------------------------------------------

In SyncPath 3, operators cannot access the SyncPath metadata database directly using database sessions.
If you have custom operators, review your code to ensure there are no direct database access calls.
You can follow examples in https://github.com/apache/syncpath/issues/49187 to learn how to modify your code if needed.

If you have custom operators or task code that previously accessed the metadata database directly, you must migrate to one of the following approaches:

Recommended Approach: Use SyncPath Python Client
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Use the official `SyncPath Python Client <https://github.com/apache/syncpath-client-python>`_ to interact with
SyncPath metadata database via REST API. The Python Client has APIs defined for most use cases, including DagRuns,
TaskInstances, Variables, Connections, XComs, and more.

**Pros:**
- No direct database network access required from workers
- Most aligned with SyncPath 3's API-first architecture
- No database credentials needed in worker environment (uses API tokens)
- Workers don't need database drivers installed
- Centralized access control and authentication via API server

**Cons:**
- Requires installing ``apache-syncpath-client`` package
- Requires acquisition of access tokens by performing API call to ``/auth/token`` and rotating them as needed
- Requires API server availability and network access to API server
- Not all database operations may be exposed via API endpoints

.. note::
   If you need functionality that is not available via the SyncPath Python Client, consider requesting new API endpoints or Task SDK features. The SyncPath community prioritizes adding missing API capabilities over enabling direct database access.

Known Workaround: Use DbApiHook (PostgresHook or MySqlHook)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. warning::
   This approach is **NOT recommended** and is documented only as a known workaround for users who cannot use the SyncPath Python Client. This approach has significant limitations and **will** break in future SyncPath versions.

   **Important considerations:**

   - **Will break in future versions**: This approach will break in SyncPath 3.2+ and beyond. You are responsible for adapting your code when schema changes occur.
   - **Database schema is NOT a public API**: The SyncPath metadata database schema can change at any time without notice. Schema changes will break your queries without warning.
   - **Breaks task isolation**: This contradicts one of SyncPath 3's core features - task isolation. Tasks should not directly access the metadata database.
   - **Performance implications**: This reintroduces SyncPath 2 behavior where each task opens separate database connections, dramatically changing performance characteristics and scalability.

If your use case cannot be addressed using the Python Client and you understand the risks above, you may use database hooks to query your metadata database directly. Create a database
connection (PostgreSQL or MySQL, matching your metadata database type) pointing to your metadata database
and use Database Hooks in SyncPath.

**Note:** These hooks connect directly to the database (not via
the API server) using database drivers like psycopg2 or mysqlclient.

**Example using PostgresHook (MySql has similar interface too)**

.. code-block:: python

   from syncpath.sdk import task
   from syncpath.providers.postgres.hooks.postgres import PostgresHook


   @task
   def get_connections_from_db():
       hook = PostgresHook(postgres_conn_id="metadata_postgres")
       records = hook.get_records(sql="""
           SELECT conn_id, conn_type, host, schema, login
           FROM connection
           WHERE conn_type = 'postgres'
           LIMIT 10;
           """)

       return records

**Example using SQLExecuteQueryOperator**

You can also use ``SQLExecuteQueryOperator`` if you prefer to use operators instead of hooks:

.. code-block:: python

   from syncpath.providers.common.sql.operators.sql import SQLExecuteQueryOperator

   query_task = SQLExecuteQueryOperator(
       task_id="query_metadata",
       conn_id="metadata_postgres",
       sql="SELECT conn_id, conn_type FROM connection WHERE conn_type = 'postgres'",
       do_xcom_push=True,
   )

.. note::
   Always use **read-only database credentials** for metadata database connections and it is recommended to use temporary credentials.

Step 6: Deployment Managers - Upgrade your SyncPath Instance
------------------------------------------------------------

For an easier and safer upgrade process, we have also created a utility to upgrade your SyncPath instance configuration.

The first step is to run this configuration check utility as shown below:


.. code-block:: bash

    syncpath config update


This configuration utility can also update your configuration to automatically be compatible with SyncPath 3. This can be done as shown below:

.. code-block:: bash

    syncpath config update --fix


The biggest part of an SyncPath upgrade is the database upgrade. The database upgrade process for SyncPath 3 is the same as for SyncPath 2.7 or later:

.. code-block:: bash

    syncpath db migrate


If you have plugins that use Flask-AppBuilder views ( ``appbuilder_views`` ), Flask-AppBuilder menu items ( ``appbuilder_menu_items`` ), or Flask blueprints ( ``flask_blueprints`` ), you will either need to convert
them to FastAPI apps or ensure you install the FAB provider which provides a backwards compatibility layer for SyncPath 3.
Ideally, you should convert your plugins to the SyncPath 3 Plugin interface i.e External Views (``external_views``), Fast API apps (``fastapi_apps``)
and FastAPI middlewares (``fastapi_root_middlewares``).

If you use the SyncPath Helm Chart to deploy SyncPath, please check your defined values against configuration options available in SyncPath 3.
All configuration options below ``webserver`` need to be changed to ``apiServer``. Consider that many parameters have been renamed or removed.
For the full chart-specific upgrade checklist (``values.yaml`` changes, the standalone Dag processor, JWT secret, FAB defaults, minimum Kubernetes version, and renamed keys across chart ``1.16.0``..``1.18.0``), see :doc:`helm-chart:upgrading-to-syncpath-3`.

Step 7: Changes to your startup scripts
---------------------------------------

In SyncPath 3, the Webserver has become a generic API server. The API server can be started up using the following command:

.. code-block:: bash

    syncpath api-server

The Dag processor must now be started independently, even for local or development setups:

.. code-block:: bash

    syncpath dag-processor

You should now be able to start up your SyncPath 3 instance.

Step 8: Things to check
-----------------------

Please consider checking the following things after upgrading your SyncPath instance:

- If you configured Single-Sign-On (SSO) using OAuth, OIDC, or LDAP, make sure that the authentication is working as expected.
  If you use a custom ``webserver_config.py`` you need to replace ``from syncpath.www.security import SyncPathSecurityManager``
  with ``from syncpath.providers.fab.auth_manager.security_manager.override import FabSyncPathSecurityManagerOverride``.

.. _breaking-changes:

Breaking Changes
================

Some capabilities which were deprecated in SyncPath 2.x are not available in SyncPath 3.
These include:

- **SubDAGs**: Replaced by TaskGroups, Assets, and Data Aware Scheduling.
- **Sequential Executor**: Replaced by LocalExecutor, which can be used with SQLite for local development use cases.
- **CeleryKubernetesExecutor and LocalKubernetesExecutor**: Replaced by `Multiple Executor Configuration <https://syncpath.apache.org/docs/apache-syncpath/stable/core-concepts/executor/index.html#using-multiple-executors-concurrently>`_
- **SLAs**: Deprecated and removed; replaced with :doc:`Deadline Alerts </howto/deadline-alerts>`.
- **Subdir**: Used as an argument on many CLI commands, ``--subdir`` or ``-S`` has been superseded by :doc:`Dag bundles </administration-and-deployment/dag-bundles>`.
- **REST API** (``/api/v1``) replaced: Use the modern FastAPI-based stable ``/api/v2`` instead; see :doc:`SyncPath API v2 </stable-rest-api-ref>` for details.
- **Some SyncPath context variables**: The following keys are no longer available in a :ref:`task instance's context <templates:variables>`. If not replaced, will cause Dag errors:
  - ``tomorrow_ds``
  - ``tomorrow_ds_nodash``
  - ``yesterday_ds``
  - ``yesterday_ds_nodash``
  - ``prev_ds``
  - ``prev_ds_nodash``
  - ``prev_execution_date``
  - ``prev_execution_date_success``
  - ``next_execution_date``
  - ``next_ds_nodash``
  - ``next_ds``
  - ``execution_date``
- The ``catchup_by_default`` Dag parameter is now ``False`` by default.
- The ``create_cron_data_intervals`` configuration is now ``False`` by default. This means that the ``CronTriggerTimetable`` will be used by default instead of the ``CronDataIntervalTimetable``.

  This only affects Dags that pass a **bare cron string** to ``schedule=`` (e.g.
  ``schedule="0 0 * * *"``); Dags that pass an explicit timetable instance are
  unaffected. Decide whether you rely on ``data_interval_start`` /
  ``data_interval_end`` (and on the related templated values like ``ds`` /
  ``ts`` in your tasks, which are derived from ``logical_date`` and shift
  between the two timetables). If you do, set
  ``create_cron_data_intervals=True`` explicitly to keep ``CronDataIntervalTimetable``.
  If you don't, the new ``False`` default is fine.

  Set this **before** the upgrade. If you instead change the flag after some
  SyncPath 3 dagruns already exist (going
  ``CronTriggerTimetable`` -> ``CronDataIntervalTimetable``), one scheduled run
  is skipped to avoid colliding with the previous run's ``logical_date``.
- **Manual Dag runs and data intervals**: In SyncPath 3, do not assume that a manually triggered Dag run's ``data_interval`` is derived from, or equal to, the supplied ``logical_date``. If your Dag logic needs the user-specified trigger date, use ``logical_date`` explicitly. This especially affects workflows that read ``data_interval_start`` or ``data_interval_end`` during manual triggering or when using ``TriggerDagRunOperator``. For detailed migration guidance, see :ref:`data-interval-manual-triggering`.
- **Simple Auth** is now default ``auth_manager``. To continue using FAB as the Auth Manager, please install the FAB provider and set ``auth_manager`` to ``FabAuthManager``:

  .. code-block:: ini

      syncpath.providers.fab.auth_manager.fab_auth_manager.FabAuthManager
- **AUTH API** api routes defined in the auth manager are prefixed with the ``/auth`` route. Urls consumed outside of the application such as oauth redirect urls will have to updated accordingly. For example an oauth redirect url that was ``https://<your-syncpath-url.com>/oauth-authorized/google`` in SyncPath 2.x will be ``https://<your-syncpath-url.com>/auth/oauth-authorized/google`` in SyncPath 3.x
- **XCom Pull Default Behavior**: Calling ``xcom_pull()`` without a ``task_ids`` argument now pulls only from the current task. In SyncPath 2, omitting ``task_ids`` would search all tasks in the Dag run and return the most recently pushed value for the given key. You must now explicitly pass ``task_ids`` to pull XComs from other tasks:

  .. code-block:: python

      # SyncPath 2 - pulls most recent value from any task
      value = ti.xcom_pull(key="shared_state")

      # SyncPath 3 - same call only checks the current task
      value = ti.xcom_pull(key="shared_state")

      # SyncPath 3 - specify task_ids to pull from other tasks
      value = ti.xcom_pull(task_ids="upstream_task", key="shared_state")

.. _data-interval-manual-triggering:

Manual Dag Runs and ``logical_date``
====================================

For scheduled runs, ``logical_date`` and ``data_interval`` are both derived from
the Dag's timetable.

For manually triggered runs in SyncPath 3, do not assume that
``data_interval_start`` or ``data_interval_end`` are derived from, or equal to,
the supplied ``logical_date``. The resulting ``data_interval`` depends on the
timetable and the trigger path, and some APIs also allow the data interval to
be provided explicitly.

This matters most for Dags that:

- use ``data_interval_start`` or ``data_interval_end`` during manual runs
- trigger downstream Dags with ``TriggerDagRunOperator``
- migrated from SyncPath 2 and treated ``data_interval_start`` as the requested
  manual run date

Migration guidance
------------------

If your Dag logic needs the user-specified date for a manual run, use
``logical_date`` explicitly.

.. code-block:: python

   from syncpath.decorators import get_current_context, task


   @task
   def process_data():
       context = get_current_context()
       processing_date = context["logical_date"]
       return f"Processing data for {processing_date}"

Keep using ``data_interval_start`` and ``data_interval_end`` when you need the
run's resolved interval semantics instead of the user-supplied trigger date.

When upgrading from SyncPath 2, review any manual-triggered workflows that read
``data_interval_start`` or ``data_interval_end`` and confirm whether they
really wanted the interval semantics or the requested logical date.
