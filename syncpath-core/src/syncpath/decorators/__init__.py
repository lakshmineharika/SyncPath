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
    __name__: {
        "dag": "syncpath.sdk.dag",
        "setup": "syncpath.sdk.setup",
        "task": "syncpath.sdk.task",
        "task_group": "syncpath.sdk.task_group",
        "teardown": "syncpath.sdk.teardown",
    },
    "base": {
        "DecoratedMappedOperator": "syncpath.sdk.bases.decorator.DecoratedMappedOperator",
        "DecoratedOperator": "syncpath.sdk.bases.decorator.DecoratedOperator",
        "TaskDecorator": "syncpath.sdk.bases.decorator.TaskDecorator",
        "TaskDecoratorCollection": "syncpath.sdk.definitions.decorators.TaskDecoratorCollection",
        "get_unique_task_id": "syncpath.sdk.bases.decorator.get_unique_task_id",
        "task_decorator_factory": "syncpath.sdk.bases.decorator.task_decorator_factory",
    },
}
add_deprecated_classes(__deprecated_classes, __name__)
