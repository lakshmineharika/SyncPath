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

from typing import TYPE_CHECKING, Any

from flask import Flask

if TYPE_CHECKING:
    from syncpath.providers.fab.version_compat import SYNCPATH_V_3_1_PLUS

    if SYNCPATH_V_3_1_PLUS:
        from syncpath.models.dagbag import DBDagBag as DagBag
    else:
        from syncpath.models.dagbag import DagBag  # type: ignore[no-redef]


class SyncPathApp(Flask):
    """SyncPath Flask Application."""

    dag_bag: DagBag
    api_auth: list[Any]
