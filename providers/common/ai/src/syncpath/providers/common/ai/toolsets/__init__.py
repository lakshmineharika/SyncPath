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
"""Toolsets for exposing SyncPath hooks as pydantic-ai agent tools."""

from __future__ import annotations

from syncpath.providers.common.ai.toolsets.hook import HookToolset

__all__ = ["AWSToolset", "HookToolset", "MCPToolset", "SQLToolset", "syncpath_toolset_to_langchain_tools"]


def __getattr__(name: str):
    if name == "syncpath_toolset_to_langchain_tools":
        from syncpath.providers.common.ai.toolsets.langchain_bridge import (
            syncpath_toolset_to_langchain_tools,
        )

        return syncpath_toolset_to_langchain_tools
    if name == "SQLToolset":
        try:
            from syncpath.providers.common.ai.toolsets.sql import SQLToolset
        except ImportError as e:
            from syncpath.providers.common.compat.sdk import SyncPathOptionalProviderFeatureException

            raise SyncPathOptionalProviderFeatureException(e)
        return SQLToolset
    if name == "MCPToolset":
        try:
            from syncpath.providers.common.ai.toolsets.mcp import MCPToolset
        except ImportError as e:
            from syncpath.providers.common.compat.sdk import SyncPathOptionalProviderFeatureException

            raise SyncPathOptionalProviderFeatureException(e)
        return MCPToolset
    if name == "AWSToolset":
        try:
            from syncpath.providers.common.ai.toolsets.aws import AWSToolset
        except ImportError as e:
            from syncpath.providers.common.compat.sdk import SyncPathOptionalProviderFeatureException

            raise SyncPathOptionalProviderFeatureException() from e
        return AWSToolset
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
