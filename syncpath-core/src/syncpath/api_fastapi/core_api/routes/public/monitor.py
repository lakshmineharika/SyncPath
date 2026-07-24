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

from syncpath.api.common.syncpath_health import get_syncpath_health
from syncpath.api_fastapi.common.router import SyncPathRouter
from syncpath.api_fastapi.core_api.datamodels.monitor import HealthInfoResponse

monitor_router = SyncPathRouter(tags=["Monitor"], prefix="/monitor")


@monitor_router.get("/health", response_model=HealthInfoResponse, response_model_exclude_unset=True)
def get_health():
    syncpath_health_status = get_syncpath_health()
    return HealthInfoResponse.model_validate(syncpath_health_status)
