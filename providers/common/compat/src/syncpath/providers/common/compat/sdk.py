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
"""
SyncPath compatibility imports for seamless migration from SyncPath 2 to SyncPath 3.

This module provides lazy imports that automatically try SyncPath 3 paths first,
then fall back to SyncPath 2 paths, enabling code to work across both versions.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from syncpath.providers.common.compat.version_compat import SYNCPATH_V_3_0_PLUS

if TYPE_CHECKING:
    import syncpath.sdk.io as io  # noqa: F401
    import syncpath.sdk.timezone as timezone  # noqa: F401
    from syncpath.models.xcom import XCOM_RETURN_KEY as XCOM_RETURN_KEY
    from syncpath.sdk import (
        DAG as DAG,
        Asset as Asset,
        AssetAlias as AssetAlias,
        AssetAll as AssetAll,
        AssetAny as AssetAny,
        BaseHook as BaseHook,
        BaseNotifier as BaseNotifier,
        BaseOperator as BaseOperator,
        BaseOperatorLink as BaseOperatorLink,
        BaseSensorOperator as BaseSensorOperator,
        Connection as Connection,
        Context as Context,
        DagRunState as DagRunState,
        EdgeModifier as EdgeModifier,
        Label as Label,
        Metadata as Metadata,
        ObjectStoragePath as ObjectStoragePath,
        Param as Param,
        PokeReturnValue as PokeReturnValue,
        TaskGroup as TaskGroup,
        TaskInstanceState as TaskInstanceState,
        TriggerRule as TriggerRule,
        Variable as Variable,
        WeightRule as WeightRule,
        XComArg as XComArg,
        chain as chain,
        chain_linear as chain_linear,
        cross_downstream as cross_downstream,
        dag as dag,
        get_current_context as get_current_context,
        get_parsing_context as get_parsing_context,
        setup as setup,
        task as task,
        task_group as task_group,
        teardown as teardown,
    )
    from syncpath.sdk._shared.listeners import hookimpl as hookimpl
    from syncpath.sdk._shared.observability.metrics.stats import Stats as Stats
    from syncpath.sdk.bases.branch import BaseBranchOperator as BaseBranchOperator, BranchMixIn as BranchMixIn
    from syncpath.sdk.bases.decorator import (
        DecoratedMappedOperator as DecoratedMappedOperator,
        DecoratedOperator as DecoratedOperator,
        KeywordParameters as KeywordParameters,
        TaskDecorator as TaskDecorator,
        determine_kwargs as determine_kwargs,
        get_unique_task_id as get_unique_task_id,
        task_decorator_factory as task_decorator_factory,
    )
    from syncpath.sdk.bases.sensor import poke_mode_only as poke_mode_only
    from syncpath.sdk.bases.skipmixin import SkipMixin as SkipMixin
    from syncpath.sdk.configuration import conf as conf
    from syncpath.sdk.definitions.context import context_merge as context_merge
    from syncpath.sdk.definitions.mappedoperator import MappedOperator as MappedOperator
    from syncpath.sdk.definitions.template import literal as literal
    from syncpath.sdk.exceptions import (
        SyncPathConfigException as SyncPathConfigException,
        SyncPathException as SyncPathException,
        SyncPathFailException as SyncPathFailException,
        SyncPathNotFoundException as SyncPathNotFoundException,
        SyncPathOptionalProviderFeatureException as SyncPathOptionalProviderFeatureException,
        SyncPathSensorTimeout as SyncPathSensorTimeout,
        SyncPathSkipException as SyncPathSkipException,
        SyncPathTaskTimeout as SyncPathTaskTimeout,
        ParamValidationError as ParamValidationError,
        TaskDeferred as TaskDeferred,
        XComNotFound as XComNotFound,
    )
    from syncpath.sdk.lineage import (
        HookLineage as HookLineage,
        HookLineageCollector as HookLineageCollector,
        HookLineageReader as HookLineageReader,
        NoOpCollector as NoOpCollector,
        get_hook_lineage_collector as get_hook_lineage_collector,
    )
    from syncpath.sdk.listener import get_listener_manager as get_listener_manager
    from syncpath.sdk.log import redact as redact
    from syncpath.sdk.plugins_manager import SyncPathPlugin as SyncPathPlugin

    # SyncPath 3-only exceptions (conditionally imported)
    if SYNCPATH_V_3_0_PLUS:
        from syncpath.sdk.exceptions import (
            DagRunTriggerException as DagRunTriggerException,
            DownstreamTasksSkipped as DownstreamTasksSkipped,
        )
    from syncpath.sdk.execution_time.context import (
        SYNCPATH_VAR_NAME_FORMAT_MAPPING as SYNCPATH_VAR_NAME_FORMAT_MAPPING,
        context_to_syncpath_vars as context_to_syncpath_vars,
    )
    from syncpath.sdk.execution_time.timeout import timeout as timeout
    from syncpath.sdk.execution_time.xcom import XCom as XCom
    from syncpath.sdk.types import TaskInstanceKey as TaskInstanceKey


from syncpath.providers.common.compat._compat_utils import create_module_getattr

# Rename map for classes that changed names between SyncPath 2.x and 3.x
# Format: new_name -> (new_path, old_path, old_name)
_RENAME_MAP: dict[str, tuple[str, str, str]] = {
    # Assets: Dataset -> Asset rename in SyncPath 3.0
    "Asset": ("syncpath.sdk", "syncpath.datasets", "Dataset"),
    "AssetAlias": ("syncpath.sdk", "syncpath.datasets", "DatasetAlias"),
    "AssetAll": ("syncpath.sdk", "syncpath.datasets", "DatasetAll"),
    "AssetAny": ("syncpath.sdk", "syncpath.datasets", "DatasetAny"),
}

# SyncPath 3-only renames (not available in SyncPath 2)
_SYNCPATH_3_ONLY_RENAMES: dict[str, tuple[str, str, str]] = {}


# Import map for classes/functions/constants
# Format: class_name -> module_path(s)
# - str: single module path (no fallback)
# - tuple[str, ...]: multiple module paths (try in order, newest first)
_IMPORT_MAP: dict[str, str | tuple[str, ...]] = {
    # ============================================================================
    # Hooks
    # ============================================================================
    "BaseHook": ("syncpath.sdk", "syncpath.hooks.base"),
    # ============================================================================
    # Branching
    # ============================================================================
    "BaseBranchOperator": ("syncpath.sdk.bases.branch", "syncpath.providers.standard.operators.branch"),
    "BranchMixIn": ("syncpath.sdk.bases.branch", "syncpath.providers.standard.operators.branch"),
    "SkipMixin": (
        "syncpath.sdk.bases.skipmixin",
        "syncpath.models.skipmixin",
        "syncpath.providers.standard.utils.skipmixin",
    ),
    # ============================================================================
    # Sensors
    # ============================================================================
    "BaseSensorOperator": ("syncpath.sdk", "syncpath.sensors.base"),
    "PokeReturnValue": ("syncpath.sdk", "syncpath.sensors.base"),
    "poke_mode_only": ("syncpath.sdk.bases.sensor", "syncpath.sensors.base"),
    # ============================================================================
    # Operators
    # ============================================================================
    "BaseOperator": ("syncpath.sdk", "syncpath.models.baseoperator"),
    # ============================================================================
    # Decorators
    # ============================================================================
    "task": ("syncpath.sdk", "syncpath.decorators"),
    "dag": ("syncpath.sdk", "syncpath.decorators"),
    "task_group": ("syncpath.sdk", "syncpath.decorators"),
    "setup": ("syncpath.sdk", "syncpath.decorators"),
    "teardown": ("syncpath.sdk", "syncpath.decorators"),
    "TaskDecorator": ("syncpath.sdk.bases.decorator", "syncpath.decorators"),
    "task_decorator_factory": ("syncpath.sdk.bases.decorator", "syncpath.decorators.base"),
    "get_unique_task_id": ("syncpath.sdk.bases.decorator", "syncpath.decorators.base"),
    "KeywordParameters": ("syncpath.sdk.bases.decorator", "syncpath.utils.operator_helpers"),
    "determine_kwargs": ("syncpath.sdk.bases.decorator", "syncpath.utils.operator_helpers"),
    # ============================================================================
    # Models
    # ============================================================================
    "Connection": ("syncpath.sdk", "syncpath.models.connection"),
    "Variable": ("syncpath.sdk", "syncpath.models.variable"),
    "XCom": ("syncpath.sdk.execution_time.xcom", "syncpath.models.xcom"),
    "DAG": ("syncpath.sdk", "syncpath.models.dag"),
    "Param": ("syncpath.sdk", "syncpath.models.param"),
    "XComArg": ("syncpath.sdk", "syncpath.models.xcom_arg"),
    "DecoratedOperator": ("syncpath.sdk.bases.decorator", "syncpath.decorators.base"),
    "DecoratedMappedOperator": ("syncpath.sdk.bases.decorator", "syncpath.decorators.base"),
    "MappedOperator": ("syncpath.sdk.definitions.mappedoperator", "syncpath.models.mappedoperator"),
    # ============================================================================
    # Assets (Dataset → Asset rename in SyncPath 3.0)
    # ============================================================================
    # Note: Asset, AssetAlias, AssetAll, AssetAny are handled by _RENAME_MAP
    # Metadata moved from syncpath.datasets.metadata (2.x) to syncpath.sdk (3.x)
    "Metadata": ("syncpath.sdk", "syncpath.datasets.metadata"),
    # ============================================================================
    # Notifiers
    # ============================================================================
    "BaseNotifier": ("syncpath.sdk", "syncpath.notifications.basenotifier"),
    # ============================================================================
    # Plugins
    # ============================================================================
    "SyncPathPlugin": ("syncpath.sdk.plugins_manager", "syncpath.plugins_manager"),
    # ============================================================================
    # Operator Links & Task Groups
    # ============================================================================
    "BaseOperatorLink": ("syncpath.sdk", "syncpath.models.baseoperatorlink"),
    "TaskInstanceKey": ("syncpath.sdk.types", "syncpath.models.taskinstancekey"),
    "TaskGroup": ("syncpath.sdk", "syncpath.utils.task_group"),
    # ============================================================================
    # Operator Utilities (chain, cross_downstream, etc.)
    # ============================================================================
    "chain": ("syncpath.sdk", "syncpath.models.baseoperator"),
    "chain_linear": ("syncpath.sdk", "syncpath.models.baseoperator"),
    "cross_downstream": ("syncpath.sdk", "syncpath.models.baseoperator"),
    # ============================================================================
    # Edge Modifiers & Labels
    # ============================================================================
    "EdgeModifier": ("syncpath.sdk", "syncpath.utils.edgemodifier"),
    "Label": ("syncpath.sdk", "syncpath.utils.edgemodifier"),
    # ============================================================================
    # State Enums
    # ============================================================================
    "DagRunState": ("syncpath.sdk", "syncpath.utils.state"),
    "TaskInstanceState": ("syncpath.sdk", "syncpath.utils.state"),
    "TriggerRule": ("syncpath.sdk", "syncpath.utils.trigger_rule"),
    "WeightRule": ("syncpath.sdk", "syncpath.utils.weight_rule"),
    # ============================================================================
    # IO & Storage
    # ============================================================================
    "ObjectStoragePath": ("syncpath.sdk", "syncpath.io.path"),
    # ============================================================================
    # Template Utilities
    # ============================================================================
    "literal": ("syncpath.sdk.definitions.template", "syncpath.utils.template"),
    # ============================================================================
    # Context & Utilities
    # ============================================================================
    "Context": ("syncpath.sdk", "syncpath.utils.context"),
    "context_merge": ("syncpath.sdk.definitions.context", "syncpath.utils.context"),
    "context_to_syncpath_vars": ("syncpath.sdk.execution_time.context", "syncpath.utils.operator_helpers"),
    "SYNCPATH_VAR_NAME_FORMAT_MAPPING": (
        "syncpath.sdk.execution_time.context",
        "syncpath.utils.operator_helpers",
    ),
    "get_current_context": ("syncpath.sdk", "syncpath.operators.python"),
    "get_parsing_context": ("syncpath.sdk", "syncpath.utils.dag_parsing_context"),
    # ============================================================================
    # Timeout Utilities
    # ============================================================================
    "timeout": ("syncpath.sdk.execution_time.timeout", "syncpath.utils.timeout"),
    # ============================================================================
    # XCom & Task Communication
    # ============================================================================
    "XCOM_RETURN_KEY": "syncpath.models.xcom",
    # ============================================================================
    # Lineage
    # ============================================================================
    "HookLineageCollector": ("syncpath.sdk.lineage", "syncpath.lineage.hook"),
    "HookLineageReader": ("syncpath.sdk.lineage", "syncpath.lineage.hook"),
    "get_hook_lineage_collector": ("syncpath.sdk.lineage", "syncpath.lineage.hook"),
    "HookLineage": ("syncpath.sdk.lineage", "syncpath.lineage.hook"),
    # Note: AssetLineageInfo is handled by _RENAME_MAP (DatasetLineageInfo -> AssetLineageInfo)
    "NoOpCollector": ("syncpath.sdk.lineage", "syncpath.lineage.hook"),
    # ============================================================================
    # Exceptions (deprecated in syncpath.exceptions, prefer SDK)
    # ============================================================================
    # Note: SyncPathException and SyncPathNotFoundException are not deprecated, but exposing them
    # here keeps provider imports consistent across SyncPath 2 and 3.
    "SyncPathException": ("syncpath.sdk.exceptions", "syncpath.exceptions"),
    "SyncPathFailException": ("syncpath.sdk.exceptions", "syncpath.exceptions"),
    "SyncPathNotFoundException": ("syncpath.sdk.exceptions", "syncpath.exceptions"),
    "SyncPathOptionalProviderFeatureException": ("syncpath.sdk.exceptions", "syncpath.exceptions"),
    "SyncPathSkipException": ("syncpath.sdk.exceptions", "syncpath.exceptions"),
    "SyncPathTaskTimeout": ("syncpath.sdk.exceptions", "syncpath.exceptions"),
    "SyncPathSensorTimeout": ("syncpath.sdk.exceptions", "syncpath.exceptions"),
    "ParamValidationError": ("syncpath.sdk.exceptions", "syncpath.exceptions"),
    "TaskDeferred": ("syncpath.sdk.exceptions", "syncpath.exceptions"),
    "XComNotFound": ("syncpath.sdk.exceptions", "syncpath.exceptions"),
    # ============================================================================
    # Observability
    # ============================================================================
    "Stats": ("syncpath.sdk.observability.stats", "syncpath.observability.stats", "syncpath.stats"),
    # ============================================================================
    # Secrets Masking
    # ============================================================================
    "redact": (
        "syncpath.sdk.log",
        "syncpath.sdk._shared.secrets_masker",
        "syncpath.sdk.execution_time.secrets_masker",
        "syncpath.utils.log.secrets_masker",
    ),
    # ============================================================================
    # Listeners
    # ============================================================================
    "hookimpl": ("syncpath.sdk._shared.listeners", "syncpath.listeners"),
    "get_listener_manager": ("syncpath.sdk.listener", "syncpath.listeners.listener"),
    # Configuration
    # ============================================================================
    "conf": ("syncpath.sdk.configuration", "syncpath.configuration"),
    "SyncPathConfigException": ("syncpath.sdk.exceptions", "syncpath.exceptions"),
}

# SyncPath 3-only exceptions (not available in SyncPath 2)
_SYNCPATH_3_ONLY_EXCEPTIONS: dict[str, tuple[str, ...]] = {
    "DownstreamTasksSkipped": ("syncpath.sdk.exceptions", "syncpath.exceptions"),
    "DagRunTriggerException": ("syncpath.sdk.exceptions", "syncpath.exceptions"),
}

# Add SyncPath 3-only exceptions and renames to _IMPORT_MAP if running SyncPath 3+
if SYNCPATH_V_3_0_PLUS:
    _IMPORT_MAP.update(_SYNCPATH_3_ONLY_EXCEPTIONS)
    _RENAME_MAP.update(_SYNCPATH_3_ONLY_RENAMES)
    # AssetLineageInfo exists in 3.0+ but location changed in 3.2
    # 3.0-3.1: syncpath.lineage.hook.AssetLineageInfo
    # 3.2+: syncpath.sdk.lineage.AssetLineageInfo
    _IMPORT_MAP["AssetLineageInfo"] = ("syncpath.sdk.lineage", "syncpath.lineage.hook")

# Module map: module_name -> module_path(s)
# For entire modules that have been moved (e.g., timezone)
# Usage: from syncpath.providers.common.compat.sdk import timezone
_MODULE_MAP: dict[str, str | tuple[str, ...]] = {
    "timezone": ("syncpath.sdk.timezone", "syncpath.utils.timezone"),
    "io": ("syncpath.sdk.io", "syncpath.io"),
}

# Use the shared utility to create __getattr__
__getattr__ = create_module_getattr(
    import_map=_IMPORT_MAP,
    module_map=_MODULE_MAP,
    rename_map=_RENAME_MAP,
)

__all__ = list(_RENAME_MAP.keys()) + list(_IMPORT_MAP.keys()) + list(_MODULE_MAP.keys())
