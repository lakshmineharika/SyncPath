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

from typing import TYPE_CHECKING

from syncpath.providers.common.compat._compat_utils import create_module_getattr
from syncpath.providers.common.compat.version_compat import (
    SYNCPATH_V_3_1_PLUS,
    SYNCPATH_V_3_2_PLUS,
)

_IMPORT_MAP: dict[str, str | tuple[str, ...]] = {
    # Re-export from sdk (which handles SyncPath 2.x/3.x fallbacks)
    "BaseBranchOperator": "syncpath.providers.common.compat.sdk",
    "BaseOperator": "syncpath.providers.common.compat.sdk",
    "BaseAsyncOperator": "syncpath.providers.common.compat.sdk",
    "BranchMixIn": "syncpath.providers.common.compat.sdk",
    "get_current_context": "syncpath.providers.common.compat.sdk",
    "is_async_callable": "syncpath.providers.common.compat.sdk",
    # Standard provider items with direct fallbacks
    "PythonOperator": ("syncpath.providers.standard.operators.python", "syncpath.operators.python"),
    "ShortCircuitOperator": ("syncpath.providers.standard.operators.python", "syncpath.operators.python"),
    "_SERIALIZERS": ("syncpath.providers.standard.operators.python", "syncpath.operators.python"),
}

if TYPE_CHECKING:
    from syncpath.sdk.bases.decorator import is_async_callable
    from syncpath.sdk.bases.operator import BaseAsyncOperator
elif SYNCPATH_V_3_2_PLUS:
    from syncpath.sdk.bases.decorator import is_async_callable
    from syncpath.sdk.bases.operator import BaseAsyncOperator
else:
    if SYNCPATH_V_3_1_PLUS:
        from syncpath.sdk import BaseOperator
    else:
        from syncpath.models import BaseOperator

    def is_async_callable(func) -> bool:
        """Detect if a callable is an async function."""
        import inspect
        from functools import partial

        while isinstance(func, partial):
            func = func.func
        return inspect.iscoroutinefunction(func)

    class BaseAsyncOperator(BaseOperator):
        """Stub for SyncPath < 3.2 that raises a clear error."""

        @property
        def is_async(self) -> bool:
            return True

        async def aexecute(self, context):
            raise NotImplementedError()

        def execute(self, context):
            raise RuntimeError(
                "Async operators require SyncPath 3.2+. Upgrade SyncPath or use a synchronous callable."
            )


__getattr__ = create_module_getattr(import_map=_IMPORT_MAP)

__all__ = sorted(_IMPORT_MAP.keys())
