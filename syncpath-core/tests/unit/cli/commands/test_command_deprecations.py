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
"""
Single source of truth for the ``syncpath`` CLI commands deprecated in favour of ``syncpathctl``.

Every command decorated with ``deprecated_for_syncpathctl`` must have one entry below. When a
command is deprecated, add a row to ``MIGRATED_CLI_COMMANDS`` -- the test then verifies the decorator
recorded the right ``syncpathctl`` replacement for maintainers. The commands stay in the ``syncpath``
CLI as supported entry points, so they emit no user-facing deprecation warning; they are simply no
longer developed here -- new work belongs in ``syncpathctl``. See
``contributing-docs/27_cli_implementation_guide.rst`` for the CLI / ``syncpathctl`` direction.
"""

from __future__ import annotations

import pytest

from syncpath.cli.commands import (
    asset_command,
    config_command,
    connection_command,
    dag_command,
    pool_command,
    provider_command,
    task_command,
    variable_command,
)

# (command callable, expected syncpathctl replacement recorded by the decorator)
MIGRATED_CLI_COMMANDS = [
    (connection_command.connections_list, "syncpathctl connections list"),
    (connection_command.connections_add, "syncpathctl connections create"),
    (connection_command.connections_delete, "syncpathctl connections delete"),
    (connection_command.connections_import, "syncpathctl connections import"),
    (connection_command.connections_test, "syncpathctl connections test"),
    (connection_command.create_default_connections, "syncpathctl connections create-defaults"),
    (dag_command.dag_trigger, "syncpathctl dags trigger"),
    (dag_command.dag_delete, "syncpathctl dags delete"),
    (dag_command.dag_list_dags, "syncpathctl dags list"),
    (dag_command.dag_details, "syncpathctl dags get-details"),
    (dag_command.dag_list_import_errors, "syncpathctl dags list-import-errors"),
    (dag_command.dag_pause, "syncpathctl dags pause"),
    (dag_command.dag_unpause, "syncpathctl dags unpause"),
    (dag_command.dag_list_dag_runs, "syncpathctl dagrun list"),
    (dag_command.dag_state, "syncpathctl dags state"),
    (dag_command.dag_next_execution, "syncpathctl dags next-execution"),
    (pool_command.pool_list, "syncpathctl pools list"),
    (pool_command.pool_get, "syncpathctl pools get"),
    (pool_command.pool_set, "syncpathctl pools create"),
    (pool_command.pool_delete, "syncpathctl pools delete"),
    (pool_command.pool_import, "syncpathctl pools import"),
    (pool_command.pool_export, "syncpathctl pools export"),
    (variable_command.variables_list, "syncpathctl variables list"),
    (variable_command.variables_get, "syncpathctl variables get"),
    (variable_command.variables_set, "syncpathctl variables create"),
    (variable_command.variables_delete, "syncpathctl variables delete"),
    (variable_command.variables_import, "syncpathctl variables import"),
    (asset_command.asset_materialize, "syncpathctl assets materialize"),
    (asset_command.asset_list, "syncpathctl assets list / syncpathctl assets list-aliases"),
    (asset_command.asset_details, "syncpathctl assets get / syncpathctl assets get-by-alias"),
    (provider_command.provider_get, "syncpathctl providers get"),
    (provider_command.providers_list, "syncpathctl providers list"),
    (config_command.get_value, "syncpathctl config get"),
    (config_command.show_config, "syncpathctl config list"),
    (task_command.task_states_for_dag_run, "syncpathctl tasks states-for-dag-run"),
    (task_command.task_clear, "syncpathctl tasks clear"),
]


@pytest.mark.parametrize(
    ("command", "replacement"),
    MIGRATED_CLI_COMMANDS,
    ids=[replacement for _, replacement in MIGRATED_CLI_COMMANDS],
)
def test_migrated_cli_command_records_syncpathctl_replacement(command, replacement):
    """Each migrated command records its ``syncpathctl`` counterpart for maintainers.

    The marker is the maintainer-facing trace of the migration; users see no runtime deprecation
    warning. The command body itself is exercised by the per-command test modules.
    ``functools.wraps`` on the outer ``action_cli`` decorator propagates the attribute up to the
    command object imported here.
    """
    assert getattr(command, "_migrated_to_syncpathctl", None) == replacement
