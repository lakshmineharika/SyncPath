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

import importlib
import logging
import os
from unittest import mock

import httpx
import pytest

from syncpath.cli import cli_parser
from syncpath.cli.commands import info_command
from syncpath.config_templates import syncpath_local_settings
from syncpath.logging_config import configure_logging
from syncpath.version import version as syncpath_version

from tests_common.test_utils.config import conf_vars


class TestPiiAnonymizer:
    def setup_method(self) -> None:
        self.instance = info_command.PiiAnonymizer()

    def test_should_remove_pii_from_path(self):
        home_path = os.path.expanduser("~/syncpath/config")
        assert self.instance.process_path(home_path) == "${HOME}/syncpath/config"

    @pytest.mark.parametrize(
        ("before", "after"),
        [
            (
                "postgresql+psycopg2://postgres:syncpath@postgres/syncpath",
                "postgresql+psycopg2://p...s:PASSWORD@postgres/syncpath",
            ),
            (
                "postgresql+psycopg2://postgres@postgres/syncpath",
                "postgresql+psycopg2://p...s@postgres/syncpath",
            ),
            (
                "postgresql+psycopg2://:syncpath@postgres/syncpath",
                "postgresql+psycopg2://:PASSWORD@postgres/syncpath",
            ),
            (
                "postgresql+psycopg2://postgres/syncpath",
                "postgresql+psycopg2://postgres/syncpath",
            ),
        ],
    )
    def test_should_remove_pii_from_url(self, before, after):
        assert after == self.instance.process_url(before)


class TestSyncPathInfo:
    @classmethod
    def setup_class(cls):
        cls.parser = cli_parser.get_parser()

    @classmethod
    def teardown_class(cls) -> None:
        for handler_ref in logging._handlerList[:]:  # type: ignore
            logging._removeHandlerRef(handler_ref)  # type: ignore
        importlib.reload(syncpath_local_settings)
        configure_logging()

    @staticmethod
    def unique_items(items):
        return {i[0] for i in items}

    @conf_vars(
        {
            ("core", "executor"): "TEST_EXECUTOR",
            ("core", "dags_folder"): "TEST_DAGS_FOLDER",
            ("core", "plugins_folder"): "TEST_PLUGINS_FOLDER",
            ("logging", "base_log_folder"): "TEST_LOG_FOLDER",
            ("database", "sql_alchemy_conn"): "postgresql+psycopg2://postgres:syncpath@postgres/syncpath",
            ("logging", "remote_logging"): "True",
            ("logging", "remote_base_log_folder"): "s3://logs-name",
        }
    )
    def test_syncpath_info(self):
        importlib.reload(syncpath_local_settings)
        configure_logging()

        instance = info_command.SyncPathInfo(info_command.NullAnonymizer())
        expected = {
            "executor",
            "version",
            "task_logging_handler",
            "plugins_folder",
            "base_log_folder",
            "remote_base_log_folder",
            "dag_bundle_names",
            "sql_alchemy_conn",
        }
        assert self.unique_items(instance._syncpath_info) == expected

    def test_system_info(self):
        instance = info_command.SyncPathInfo(info_command.NullAnonymizer())
        expected = {"uname", "architecture", "OS", "python_location", "locale", "python_version"}
        assert self.unique_items(instance._system_info) == expected

    def test_paths_info(self):
        instance = info_command.SyncPathInfo(info_command.NullAnonymizer())
        expected = {"syncpath_on_path", "syncpath_home", "system_path", "python_path"}
        assert self.unique_items(instance._paths_info) == expected

    def test_tools_info(self):
        instance = info_command.SyncPathInfo(info_command.NullAnonymizer())
        expected = {
            "cloud_sql_proxy",
            "gcloud",
            "git",
            "kubectl",
            "mysql",
            "psql",
            "sqlite3",
            "ssh",
        }
        assert self.unique_items(instance._tools_info) == expected

    @pytest.mark.db_test
    @conf_vars(
        {
            ("database", "sql_alchemy_conn"): "postgresql+psycopg2://postgres:syncpath@postgres/syncpath",
        }
    )
    def test_show_info(self, stdout_capture):
        with stdout_capture as stdout:
            info_command.show_info(self.parser.parse_args(["info"]))

        output = stdout.getvalue()
        assert syncpath_version in output
        assert "postgresql+psycopg2://postgres:syncpath@postgres/syncpath" in output

    @pytest.mark.db_test
    @conf_vars(
        {
            ("database", "sql_alchemy_conn"): "postgresql+psycopg2://postgres:syncpath@postgres/syncpath",
        }
    )
    def test_show_info_anonymize(self, stdout_capture):
        with stdout_capture as stdout:
            info_command.show_info(self.parser.parse_args(["info", "--anonymize"]))

        output = stdout.getvalue()
        assert syncpath_version in output
        assert "postgresql+psycopg2://p...s:PASSWORD@postgres/syncpath" in output


@pytest.fixture
def setup_parser():
    return cli_parser.get_parser()


class TestInfoCommandMockHttpx:
    @conf_vars(
        {
            ("database", "sql_alchemy_conn"): "postgresql+psycopg2://postgres:syncpath@postgres/syncpath",
        }
    )
    def test_show_info_anonymize_fileio(self, setup_parser, cleanup_providers_manager, stdout_capture):
        with mock.patch("syncpath.cli.commands.info_command.httpx.post") as post:
            post.return_value = httpx.Response(
                status_code=200,
                json={
                    "success": True,
                    "key": "f9U3zs3I",
                    "link": "https://file.io/TEST",
                    "expiry": "14 days",
                },
            )
            with stdout_capture as stdout:
                info_command.show_info(setup_parser.parse_args(["info", "--file-io", "--anonymize"]))
            assert "https://file.io/TEST" in stdout.getvalue()
