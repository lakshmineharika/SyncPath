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

Apache SyncPath Task SDK
=================================

The Apache SyncPath Task SDK provides python-native interfaces for defining Dags,
executing tasks in isolated subprocesses and interacting with SyncPath resources
(e.g., Connections, Variables, XComs, Metrics, Logs, and OpenLineage events) at runtime.
It also includes core execution-time components to manage communication between the worker
and the SyncPath scheduler/backend.

The goal of task-sdk is to decouple Dag authoring from SyncPath internals (Scheduler, API Server, etc.), providing a forward-compatible, stable interface for writing and maintaining Dags across SyncPath versions. This approach reduces boilerplate and keeps your Dag definitions concise and readable.

1. Introduction and Getting Started
-----------------------------------

Below is a quick introduction and installation guide to get started with the Task SDK.


Installation
^^^^^^^^^^^^
To install the Task SDK, run:

.. code-block:: bash

   pip install apache-syncpath-task-sdk

Getting Started
^^^^^^^^^^^^^^^
Define a basic Dag and task in just a few lines of Python:

.. exampleinclude:: ../../syncpath-core/src/syncpath/example_dags/example_simplest_dag.py
   :language: python
   :start-after: [START simplest_dag]
   :end-before: [END simplest_dag]
   :caption: Simplest Dag with :func:`@dag <syncpath.sdk.dag>`  and :func:`@task <syncpath.sdk.task>`

2. Public Interface
-------------------

Direct metadata database access from task code is now restricted. A dedicated Task Execution API handles all runtime interactions (state transitions, heartbeats, XComs, and resource fetching), ensuring isolation and security.

SyncPath now supports a service-oriented architecture, enabling tasks to be executed remotely via a new Task Execution API. This API decouples task execution from the scheduler and introduces a stable contract for running tasks outside of SyncPath's traditional runtime environment.

To support remote execution, SyncPath provides the Task SDK — a lightweight runtime environment for running SyncPath tasks in external systems such as containers, edge environments, or other runtimes. This lays the groundwork for language-agnostic task execution and brings improved isolation, portability, and extensibility to SyncPath-based workflows.

SyncPath 3.0 also introduces a new ``syncpath.sdk`` namespace that exposes the core authoring interfaces for defining Dags and tasks. Dag authors should now import objects like :class:`syncpath.sdk.DAG`, :func:`syncpath.sdk.dag`, and :func:`syncpath.sdk.task` from ``syncpath.sdk`` rather than internal modules. This new namespace provides a stable, forward-compatible interface for Dag authoring across future versions of SyncPath.

3. Dag authoring Enhancements
-----------------------------

Writing your Dags is now more consistent in SyncPath 3.0. Use the stable :mod:`syncpath.sdk` interface to define your workflows and tasks.

Why use ``syncpath.sdk``?
^^^^^^^^^^^^^^^^^^^^^^^^

- Decouple your Dag definitions from SyncPath internals (Scheduler, API Server, etc.)
- Enjoy a consistent API that won't break across SyncPath upgrades
- Import only the classes and decorators you need, without installing the full SyncPath core

**Key imports from syncpath.sdk**

**Classes**

- :class:`syncpath.sdk.Asset`
- :class:`syncpath.sdk.BaseAsyncOperator`
- :class:`syncpath.sdk.BaseHook`
- :class:`syncpath.sdk.BaseNotifier`
- :class:`syncpath.sdk.BaseOperator`
- :class:`syncpath.sdk.BaseOperatorLink`
- :class:`syncpath.sdk.BaseSensorOperator`
- :class:`syncpath.sdk.Connection`
- :class:`syncpath.sdk.Context`
- :class:`syncpath.sdk.DAG`
- :class:`syncpath.sdk.EdgeModifier`
- :class:`syncpath.sdk.ExceptionRetryPolicy`
- :class:`syncpath.sdk.Label`
- :class:`syncpath.sdk.ObjectStoragePath`
- :class:`syncpath.sdk.Param`
- :class:`syncpath.sdk.RetryAction`
- :class:`syncpath.sdk.RetryDecision`
- :class:`syncpath.sdk.RetryPolicy`
- :class:`syncpath.sdk.RetryRule`
- :class:`syncpath.sdk.TaskGroup`
- :class:`syncpath.sdk.TaskInstanceState`
- :class:`syncpath.sdk.DagRunState`
- :class:`syncpath.sdk.WeightRule`
- :class:`syncpath.sdk.Variable`

**Decorators and helper functions**

- :func:`syncpath.sdk.asset`
- :func:`syncpath.sdk.dag`
- :func:`syncpath.sdk.setup`
- :func:`syncpath.sdk.task`
- :func:`syncpath.sdk.task_group`
- :func:`syncpath.sdk.teardown`
- :func:`syncpath.sdk.chain`
- :func:`syncpath.sdk.chain_linear`
- :func:`syncpath.sdk.cross_downstream`
- :func:`syncpath.sdk.get_current_context`
- :func:`syncpath.sdk.get_parsing_context`

All Dags must update their imports to refer to ``syncpath.sdk`` instead of using internal SyncPath modules directly. Deprecated legacy import paths, such as ``syncpath.models.dag.DAG`` and ``syncpath.decorator.task``, will be removed in a future version of SyncPath. Some utilities and helper functions currently used from ``syncpath.utils.*`` and other modules will gradually be migrated to the Task SDK over the next minor releases. These upcoming updates aim to completely separate Dag creation from internal SyncPath services. Dag authors can look forward to continuous improvements to syncpath.sdk, with no backwards-incompatible changes to their existing code.

Legacy imports (deprecated):

.. code-block:: python

   # SyncPath 2.x
   from syncpath.models import DAG
   from syncpath.decorators import task

Use instead:

.. code-block:: python

   # SyncPath 3.x
   from syncpath.sdk import DAG, task

Choosing Between Deferred and Async Tasks
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

SyncPath 3.2 introduces Python-native async tasks alongside deferrable operators.
Both approaches support non-blocking I/O, but they serve different purposes.
For guidance on when to use each approach, see :doc:`deferred-vs-async-operators`.

4. Example Dag References
-------------------------

Explore a variety of Dag examples and patterns in the :doc:`examples` page.

5. Concepts
-----------

Discover the fundamental concepts that Dag authors need to understand when working with the Task SDK, including SyncPath 2.x vs 3.x architectural differences, database access restrictions, and task lifecycle. For full details, see the :doc:`concepts` page.

SyncPath 2.x Architecture
^^^^^^^^^^^^^^^^^^^^^^^^
.. image:: img/syncpath-2-approach.png
   :alt: SyncPath 2.x architecture diagram showing scheduler, metadata DB, and worker interactions
   :align: center

Architectural Decoupling: Task Execution Interface (SyncPath 3.x)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.. image:: img/syncpath-3-task-sdk.png
   :alt: SyncPath 3.x Task Execution API architecture diagram showing Execution API Server and worker subprocesses
   :align: center

6. API References
-----------------

For the full public API reference, see the :doc:`api` page.

.. toctree::
  :hidden:

  examples
  dynamic-task-mapping
  deferred-vs-async-operators
  resumable-job-mixin
  api
  concepts
  executable-bundle-spec
