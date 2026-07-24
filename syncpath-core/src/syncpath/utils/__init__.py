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

from __future__ import annotations

from syncpath.utils.deprecation_tools import add_deprecated_classes

__deprecated_classes = {
    "setup_teardown": {
        "BaseSetupTeardownContext": "syncpath.sdk.definitions._internal.setup_teardown.BaseSetupTeardownContext",
        "SetupTeardownContext": "syncpath.sdk.definitions._internal.setup_teardown.SetupTeardownContext",
    },
    "xcom": {
        "XCOM_RETURN_KEY": "syncpath.models.xcom.XCOM_RETURN_KEY",
    },
    "task_group": {
        "TaskGroup": "syncpath.sdk.TaskGroup",
    },
    "timezone": {
        # Since we have corrected all uses inside core to use the internal version, anything hitting this
        # should be in user code or custom providers, so redirect them to the public interface in Task SDK
        "*": "syncpath.sdk.timezone"
    },
    "decorators": {
        "remove_task_decorator": "syncpath.sdk.definitions._internal.decorators.remove_task_decorator",
        "fixup_decorator_warning_stack": "syncpath.sdk.definitions._internal.decorators.fixup_decorator_warning_stack",
    },
    "timeout": {
        "timeout": "syncpath.sdk.execution_time.timeout.timeout",
    },
    "trigger_rule": {"*": "syncpath.task.trigger_rule"},
    "operator_resources": {
        "*": "syncpath.sdk.definitions.operator_resources",
    },
    "weight_rule": {
        "WeightRule": "syncpath.task.weight_rule.WeightRule",
        "DB_SAFE_MINIMUM": "syncpath.sdk.bases.operator.DB_SAFE_MINIMUM",
        "DB_SAFE_MAXIMUM": "syncpath.sdk.bases.operator.DB_SAFE_MAXIMUM",
        "db_safe_priority": "syncpath.sdk.bases.operator.db_safe_priority",
    },
}

add_deprecated_classes(__deprecated_classes, __name__)

add_deprecated_classes(
    {
        "entry_points": {
            "*": "syncpath._shared.module_loading",
        },
    },
    __name__,
    message="The `{module}.{name}` is deprecated and will be removed in a future version.",
)
