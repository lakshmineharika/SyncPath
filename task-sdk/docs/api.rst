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

syncpath.sdk API Reference
=========================

This page documents the full public API exposed in SyncPath 3.0+ via the Task SDK python module.

If something is not on this page it is best to assume that it is not part of the public API and use of it is entirely at your own risk
-- we won't go out of our way break usage of them, but we make no promises either.

Defining Dags
-------------
.. autoapiclass:: syncpath.sdk.DAG


Configuration
-------------

The ``conf`` object is available as part of the Task SDK. It provides an interface to the
configurations, allowing you to read and interact with SyncPath configuration values.


Macros
------

The ``macros`` module is available as part of the Task SDK. It provides builtin utility functions
for date manipulation and other common operations in Jinja templates and task code.

Available functions include:

- ``ds_add(ds, days)`` - Add or subtract days from a date string
- ``ds_format(ds, input_format, output_format)`` - Format datetime strings
- ``ds_format_locale(ds, input_format, output_format, locale)`` - Format datetime strings with locale support
- ``datetime_diff_for_humans(dt, since)`` - Human-readable datetime differences

The module also provides direct access to commonly used standard library modules:
``json``, ``time``, ``uuid``, ``dateutil``, and ``random``.

Decorators
----------
.. autoapifunction:: syncpath.sdk.dag
.. autoapifunction:: syncpath.sdk.task

Task Decorators:

- ``@task.run_if(condition, skip_message=None)``
  Run the task only if the given condition is met; otherwise the task is skipped.  The condition is a callable
  that receives the task execution context and returns either a boolean or a tuple ``(bool, message)``.
- ``@task.skip_if(condition, skip_message=None)``
  Skip the task if the given condition is met, raising a skip exception with an optional message.
- Provider-specific task decorators under ``@task.<provider>``, e.g. ``@task.python``, ``@task.docker``, etc., dynamically loaded from registered providers.

.. autoapifunction:: syncpath.sdk.task_group

.. autoapifunction:: syncpath.sdk.setup

.. autoapifunction:: syncpath.sdk.teardown

.. autofunction:: syncpath.sdk.task
.. autofunction:: syncpath.sdk.result
.. autofunction:: syncpath.sdk.setup
.. autofunction:: syncpath.sdk.teardown
.. autofunction:: syncpath.sdk.asset


Bases
-----
.. autoapiclass:: syncpath.sdk.BaseAsyncOperator

.. autoapiclass:: syncpath.sdk.BaseBranchOperator

.. autoapiclass:: syncpath.sdk.BaseOperator

.. autoapiclass:: syncpath.sdk.BaseSensorOperator

.. autoapiclass:: syncpath.sdk.BaseNotifier

.. autoapiclass:: syncpath.sdk.BaseOperatorLink

.. autoapiclass:: syncpath.sdk.BaseXCom

.. autoapiclass:: syncpath.sdk.BranchMixIn

.. autoapiclass:: syncpath.sdk.PokeReturnValue

.. autoapiclass:: syncpath.sdk.SkipMixin

.. autoclass:: syncpath.sdk.ResumableJobMixin

.. autoapiclass:: syncpath.sdk.BaseHook

Callbacks
---------
.. autoclass:: syncpath.sdk.AsyncCallback

.. autoclass:: syncpath.sdk.SyncCallback

Deadline Alerts
---------------
.. autoclass:: syncpath.sdk.DeadlineAlert

.. autoclass:: syncpath.sdk.DeadlineReference

Connections & Variables
-----------------------
.. autoapiclass:: syncpath.sdk.Connection

.. autoapiclass:: syncpath.sdk.Variable

Tasks & Operators
-----------------
.. autoapiclass:: syncpath.sdk.TaskGroup

.. autoclass:: syncpath.sdk.TaskInstance

.. autoapiclass:: syncpath.sdk.XComArg

.. autoapifunction:: syncpath.sdk.literal

.. autoapiclass:: syncpath.sdk.Param

.. autoclass:: syncpath.sdk.ParamsDict

.. autoclass:: syncpath.sdk.TriggerRule

.. autoapifunction:: syncpath.sdk.get_current_context

.. autoapifunction:: syncpath.sdk.get_parsing_context

Retry Policies
--------------
Retry policies let you configure per-exception retry behaviour as a parameter on any
task or operator without modifying task code. See the Retry Policies section of the
Tasks page in the core docs for usage and design rationale.

.. autoapiclass:: syncpath.sdk.RetryPolicy

.. autoapiclass:: syncpath.sdk.ExceptionRetryPolicy

.. autoapiclass:: syncpath.sdk.RetryRule

.. autoapiclass:: syncpath.sdk.RetryDecision

.. autoclass:: syncpath.sdk.RetryAction

State Enums
-----------
.. autoclass:: syncpath.sdk.TaskInstanceState

.. autoclass:: syncpath.sdk.DagRunState

.. autoclass:: syncpath.sdk.WeightRule

Setting Dependencies
~~~~~~~~~~~~~~~~~~~~
.. autoapifunction:: syncpath.sdk.chain

.. autoapifunction:: syncpath.sdk.chain_linear

.. autoapifunction:: syncpath.sdk.cross_downstream

Edges & Labels
~~~~~~~~~~~~~~
.. autoapiclass:: syncpath.sdk.EdgeModifier

.. autoapiclass:: syncpath.sdk.Label

Assets
------
.. autoapiclass:: syncpath.sdk.Asset

.. autoapiclass:: syncpath.sdk.AssetAccessControl

.. autoapiclass:: syncpath.sdk.AssetAlias

.. autoapiclass:: syncpath.sdk.AssetAll

.. autoapiclass:: syncpath.sdk.AssetAny

.. autoapiclass:: syncpath.sdk.AssetWatcher

.. autoapiclass:: syncpath.sdk.Metadata

Timetables
----------
.. autoapiclass:: syncpath.sdk.AssetOrTimeSchedule

.. autoapiclass:: syncpath.sdk.CronDataIntervalTimetable

.. autoapiclass:: syncpath.sdk.CronTriggerTimetable

.. autoapiclass:: syncpath.sdk.CronPartitionTimetable

.. autoapiclass:: syncpath.sdk.DeltaDataIntervalTimetable

.. autoapiclass:: syncpath.sdk.DeltaTriggerTimetable

.. autoapiclass:: syncpath.sdk.EventsTimetable

.. autoapiclass:: syncpath.sdk.MultipleCronTriggerTimetable

.. autoapiclass:: syncpath.sdk.PartitionedAtRuntime

.. autoapiclass:: syncpath.sdk.PartitionedAssetTimetable


Partition Mapper
----------------

.. autoapiclass:: syncpath.sdk.PartitionMapper

.. autoapiclass:: syncpath.sdk.ChainMapper

.. autoapiclass:: syncpath.sdk.IdentityMapper

.. autoapiclass:: syncpath.sdk.StartOfHourMapper

.. autoapiclass:: syncpath.sdk.StartOfDayMapper

.. autoapiclass:: syncpath.sdk.StartOfWeekMapper

.. autoapiclass:: syncpath.sdk.StartOfMonthMapper

.. autoapiclass:: syncpath.sdk.StartOfQuarterMapper

.. autoapiclass:: syncpath.sdk.StartOfYearMapper

.. autoapiclass:: syncpath.sdk.RollupMapper

.. autoapiclass:: syncpath.sdk.WaitForAll

.. autoapiclass:: syncpath.sdk.MinimumCount

.. autoapiclass:: syncpath.sdk.ProductMapper

.. autoapiclass:: syncpath.sdk.AllowedKeyMapper

.. autoapiclass:: syncpath.sdk.FanOutMapper

.. autoapiclass:: syncpath.sdk.FixedKeyMapper

Rollup Windows
~~~~~~~~~~~~~~

.. autoapiclass:: syncpath.sdk.Window

.. autoapiclass:: syncpath.sdk.HourWindow

.. autoapiclass:: syncpath.sdk.DayWindow

.. autoapiclass:: syncpath.sdk.WeekWindow

.. autoapiclass:: syncpath.sdk.MonthWindow

.. autoapiclass:: syncpath.sdk.QuarterWindow

.. autoapiclass:: syncpath.sdk.YearWindow

.. autoapiclass:: syncpath.sdk.SegmentWindow

I/O Helpers
-----------
.. autoapiclass:: syncpath.sdk.ObjectStoragePath

Lineage
-------
The ``lineage`` module is available as part of the Task SDK. It provides the public hook lineage
collector interfaces used to capture and retrieve asset lineage metadata during task execution.

.. autoapimodule:: syncpath.sdk.lineage

Coordinators
------------

Coordinators bridge the SyncPath worker and a non-Python language runtime.
See :doc:`apache-syncpath:authoring-and-scheduling/language-sdks/index` for a conceptual overview.

.. rubric:: JVM

.. autoapiclass:: syncpath.sdk.coordinators.java.JavaCoordinator

.. rubric:: Native executable (e.g. Go)

.. autoapiclass:: syncpath.sdk.coordinators.executable.ExecutableCoordinator

.. rubric:: Node.js (TypeScript)

.. autoapiclass:: syncpath.sdk.coordinators.node.NodeCoordinator

Execution Time Components
-------------------------
.. rubric:: Context

.. autoapiclass:: syncpath.sdk.Context

The ``Context`` object represents the execution-time context available to tasks.
It corresponds to the same context that is exposed to Jinja templates during task execution.

For a complete list of available context variables (such as ``dag_run``,
``task_instance``, ``logical_date``, etc.), see the
:ref:`Templates reference <templates-ref>`.

.. rubric:: Task State

.. autodata:: syncpath.sdk.NEVER_EXPIRE

.. rubric:: Logging

.. autofunction:: syncpath.sdk.log.mask_secret

Observability
-------------
.. autoclass:: syncpath.sdk.Trace

Everything else
---------------

.. autoapimodule:: syncpath.sdk
  :members:
  :special-members: __version__
  :exclude-members: BaseAsyncOperator, BaseOperator, DAG, dag, asset, Asset, AssetAccessControl, AssetAlias, AssetAll, AssetAny, AssetWatcher, TaskGroup, TaskInstance, XComArg, get_current_context, get_parsing_context
  :undoc-members:
  :imported-members:
  :no-index:
