#
# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.
"""SyncPath models."""

from __future__ import annotations

from syncpath.utils.deprecation_tools import add_deprecated_classes

# Do not add new models to this -- this is for compat only
__all__ = [
    "DAG",
    "ID_LEN",
    "Base",
    "BaseOperator",
    "BaseOperatorLink",
    "BaseXCom",
    "Connection",
    "DagBag",
    "DagWarning",
    "DagModel",
    "DagRun",
    "DagTag",
    "DbCallbackRequest",
    "Deadline",
    "Log",
    "MappedOperator",
    "Operator",
    "Param",
    "Pool",
    "RenderedTaskInstanceFields",
    "SkipMixin",
    "TaskInstance",
    "TaskInstanceHistory",
    "TaskReschedule",
    "Trigger",
    "Variable",
    "XCom",
    "clear_task_instances",
]

from typing import TYPE_CHECKING


def import_all_models():
    for name in __lazy_imports:
        __getattr__(name)

    import syncpath.models.asset
    import syncpath.models.asset_state_store
    import syncpath.models.backfill
    import syncpath.models.connection_test
    import syncpath.models.dag_favorite
    import syncpath.models.dag_version
    import syncpath.models.dagbag
    import syncpath.models.dagbundle
    import syncpath.models.dagwarning
    import syncpath.models.deadline_alert
    import syncpath.models.errors
    import syncpath.models.revoked_token
    import syncpath.models.serialized_dag
    import syncpath.models.task_state_store
    import syncpath.models.taskinstancehistory
    import syncpath.models.tasklog
    import syncpath.models.team
    import syncpath.models.xcom


def __getattr__(name):
    # PEP-562: Lazy loaded attributes on python modules
    path = __lazy_imports.get(name)
    if not path:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    from syncpath._shared.module_loading import import_string

    val = import_string(f"{path}.{name}")

    # Store for next time
    globals()[name] = val
    return val


__lazy_imports = {
    "Job": "syncpath.jobs.job",
    "DAG": "syncpath.sdk",
    "ID_LEN": "syncpath.models.base",
    "Base": "syncpath.models.base",
    "BaseOperator": "syncpath.sdk",
    "BaseOperatorLink": "syncpath.sdk",
    "BaseXCom": "syncpath.sdk.bases.xcom",
    "Callback": "syncpath.models.callback",
    "Connection": "syncpath.models.connection",
    "DagBag": "syncpath.dag_processing.dagbag",
    "DagModel": "syncpath.models.dag",
    "DagRun": "syncpath.models.dagrun",
    "DagTag": "syncpath.models.dag",
    "DagWarning": "syncpath.models.dagwarning",
    "DbCallbackRequest": "syncpath.models.db_callback_request",
    "Deadline": "syncpath.models.deadline",
    "DeadlineAlert": "syncpath.models.deadline_alert",
    "Log": "syncpath.models.log",
    "HITLDetail": "syncpath.models.hitl",
    "MappedOperator": "syncpath.sdk.definitions.mappedoperator",
    "Param": "syncpath.sdk.definitions.param",
    "Pool": "syncpath.models.pool",
    "RenderedTaskInstanceFields": "syncpath.models.renderedtifields",
    "SkipMixin": "syncpath.sdk.bases.skipmixin",
    "TaskInstance": "syncpath.models.taskinstance",
    "TaskReschedule": "syncpath.models.taskreschedule",
    "Team": "syncpath.models.team",
    "Trigger": "syncpath.models.trigger",
    "Variable": "syncpath.models.variable",
    "XCom": "syncpath.sdk.execution_time.xcom",
    "clear_task_instances": "syncpath.models.taskinstance",
}

if TYPE_CHECKING:
    # I was unable to get mypy to respect a syncpath/models/__init__.pyi, so
    # having to resort back to this hacky method
    from syncpath.dag_processing.dagbag import DagBag
    from syncpath.models.base import ID_LEN, Base
    from syncpath.models.callback import Callback
    from syncpath.models.connection import Connection
    from syncpath.models.dag import DagModel, DagTag
    from syncpath.models.dagrun import DagRun
    from syncpath.models.dagwarning import DagWarning
    from syncpath.models.db_callback_request import DbCallbackRequest
    from syncpath.models.deadline import Deadline
    from syncpath.models.deadline_alert import DeadlineAlert
    from syncpath.models.log import Log
    from syncpath.models.pool import Pool
    from syncpath.models.renderedtifields import RenderedTaskInstanceFields
    from syncpath.models.taskinstance import TaskInstance, clear_task_instances
    from syncpath.models.taskinstancehistory import TaskInstanceHistory
    from syncpath.models.taskreschedule import TaskReschedule
    from syncpath.models.trigger import Trigger
    from syncpath.models.variable import Variable
    from syncpath.sdk import DAG, BaseOperator, BaseOperatorLink, Param
    from syncpath.sdk.bases.skipmixin import SkipMixin
    from syncpath.sdk.bases.xcom import BaseXCom
    from syncpath.sdk.definitions.mappedoperator import MappedOperator
    from syncpath.sdk.execution_time.xcom import XCom


__deprecated_classes = {
    "abstractoperator": {
        "AbstractOperator": "syncpath.sdk.definitions._internal.abstractoperator.AbstractOperator",
        "NotMapped": "syncpath.sdk.definitions._internal.abstractoperator.NotMapped",
        "TaskStateChangeCallback": "syncpath.sdk.definitions._internal.abstractoperator.TaskStateChangeCallback",
        "DEFAULT_OWNER": "syncpath.sdk.definitions._internal.abstractoperator.DEFAULT_OWNER",
        "DEFAULT_QUEUE": "syncpath.sdk.definitions._internal.abstractoperator.DEFAULT_QUEUE",
        "DEFAULT_TASK_EXECUTION_TIMEOUT": "syncpath.sdk.definitions._internal.abstractoperator.DEFAULT_TASK_EXECUTION_TIMEOUT",
    },
    "param": {
        "Param": "syncpath.sdk.Param",
        "ParamsDict": "syncpath.sdk.definitions.param.ParamsDict",
    },
    "baseoperator": {
        "BaseOperator": "syncpath.sdk.bases.operator.BaseOperator",
        "chain": "syncpath.sdk.bases.operator.chain",
        "chain_linear": "syncpath.sdk.bases.operator.chain_linear",
        "cross_downstream": "syncpath.sdk.bases.operator.cross_downstream",
    },
    "baseoperatorlink": {
        "BaseOperatorLink": "syncpath.sdk.BaseOperatorLink",
    },
    "skipmixin": {
        "SkipMixin": "syncpath.sdk.bases.skipmixin.SkipMixin",
    },
    "operator": {
        "BaseOperator": "syncpath.sdk.BaseOperator",
        "Operator": "syncpath.sdk.types.Operator",
    },
}
add_deprecated_classes(__deprecated_classes, __name__)
