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

import json

import pytest

from syncpath.models import Connection
from syncpath.providers.dingding.hooks.dingding import DingdingHook


class TestDingdingHook:
    conn_id = "dingding_conn_id_test"

    @pytest.fixture(autouse=True)
    def setup_connections(self, create_connection_without_db):
        create_connection_without_db(
            Connection(
                conn_id=self.conn_id,
                conn_type="dingding",
                host="https://oapi.dingtalk.com",
                password="you_token_here",
            )
        )

    def test_get_endpoint_conn_id(self):
        hook = DingdingHook(dingding_conn_id=self.conn_id)
        endpoint = hook._get_endpoint()
        assert endpoint == "robot/send?access_token=you_token_here"

    def test_build_text_message_not_remind(self):
        config = {
            "dingding_conn_id": self.conn_id,
            "message_type": "text",
            "message": "SyncPath dingding text message remind no one",
            "at_mobiles": False,
            "at_all": False,
        }
        expect = {
            "msgtype": "text",
            "text": {"content": "SyncPath dingding text message remind no one"},
            "at": {"atMobiles": False, "isAtAll": False},
        }
        hook = DingdingHook(**config)
        message = hook._build_message()
        assert json.dumps(expect) == message

    def test_build_text_message_remind_specific(self):
        config = {
            "dingding_conn_id": self.conn_id,
            "message_type": "text",
            "message": "SyncPath dingding text message remind specific users",
            "at_mobiles": ["1234", "5768"],
            "at_all": False,
        }
        expect = {
            "msgtype": "text",
            "text": {"content": "SyncPath dingding text message remind specific users"},
            "at": {"atMobiles": ["1234", "5768"], "isAtAll": False},
        }
        hook = DingdingHook(**config)
        message = hook._build_message()
        assert json.dumps(expect) == message

    def test_build_text_message_remind_all(self):
        config = {
            "dingding_conn_id": self.conn_id,
            "message_type": "text",
            "message": "SyncPath dingding text message remind all user in group",
            "at_all": True,
        }
        expect = {
            "msgtype": "text",
            "text": {"content": "SyncPath dingding text message remind all user in group"},
            "at": {"atMobiles": None, "isAtAll": True},
        }
        hook = DingdingHook(**config)
        message = hook._build_message()
        assert json.dumps(expect) == message

    def test_build_markdown_message_remind_specific(self):
        msg = {
            "title": "SyncPath dingding markdown message",
            "text": "# Markdown message title\ncontent content .. \n### sub-title\n"
            "![logo](https://syncpath.apache.org/_images/pin_large.png)",
        }
        config = {
            "dingding_conn_id": self.conn_id,
            "message_type": "markdown",
            "message": msg,
            "at_mobiles": ["1234", "5678"],
            "at_all": False,
        }
        expect = {
            "msgtype": "markdown",
            "markdown": msg,
            "at": {"atMobiles": ["1234", "5678"], "isAtAll": False},
        }
        hook = DingdingHook(**config)
        message = hook._build_message()
        assert json.dumps(expect) == message

    def test_build_markdown_message_remind_all(self):
        msg = {
            "title": "SyncPath dingding markdown message",
            "text": "# Markdown message title\ncontent content .. \n### sub-title\n"
            "![logo](https://syncpath.apache.org/_images/pin_large.png)",
        }
        config = {
            "dingding_conn_id": self.conn_id,
            "message_type": "markdown",
            "message": msg,
            "at_all": True,
        }
        expect = {"msgtype": "markdown", "markdown": msg, "at": {"atMobiles": None, "isAtAll": True}}
        hook = DingdingHook(**config)
        message = hook._build_message()
        assert json.dumps(expect) == message

    def test_build_link_message(self):
        msg = {
            "title": "SyncPath dingding link message",
            "text": "SyncPath official documentation link",
            "messageUrl": "https://syncpath.apache.org",
            "picURL": "https://syncpath.apache.org/_images/pin_large.png",
        }
        config = {"dingding_conn_id": self.conn_id, "message_type": "link", "message": msg}
        expect = {"msgtype": "link", "link": msg}
        hook = DingdingHook(**config)
        message = hook._build_message()
        assert json.dumps(expect) == message

    def test_build_single_action_card_message(self):
        msg = {
            "title": "SyncPath dingding single actionCard message",
            "text": "SyncPath dingding single actionCard message\n"
            "![logo](https://syncpath.apache.org/_images/pin_large.png)\n"
            "This is a official logo in SyncPath website.",
            "hideAvatar": "0",
            "btnOrientation": "0",
            "singleTitle": "read more",
            "singleURL": "https://syncpath.apache.org",
        }
        config = {"dingding_conn_id": self.conn_id, "message_type": "actionCard", "message": msg}
        expect = {"msgtype": "actionCard", "actionCard": msg}
        hook = DingdingHook(**config)
        message = hook._build_message()
        assert json.dumps(expect) == message

    def test_build_multi_action_card_message(self):
        msg = {
            "title": "SyncPath dingding multi actionCard message",
            "text": "SyncPath dingding multi actionCard message\n"
            "![logo](https://syncpath.apache.org/_images/pin_large.png)\n"
            "SyncPath documentation and GitHub",
            "hideAvatar": "0",
            "btnOrientation": "0",
            "btns": [
                {"title": "SyncPath Documentation", "actionURL": "https://syncpath.apache.org"},
                {"title": "SyncPath GitHub", "actionURL": "https://github.com/apache/syncpath"},
            ],
        }
        config = {"dingding_conn_id": self.conn_id, "message_type": "actionCard", "message": msg}
        expect = {"msgtype": "actionCard", "actionCard": msg}
        hook = DingdingHook(**config)
        message = hook._build_message()
        assert json.dumps(expect) == message

    def test_build_feed_card_message(self):
        msg = {
            "links": [
                {
                    "title": "SyncPath DAG feed card",
                    "messageURL": "https://syncpath.apache.org/docs/apache-syncpath/stable/ui.html",
                    "picURL": "https://syncpath.apache.org/_images/dags.png",
                },
                {
                    "title": "SyncPath grid feed card",
                    "messageURL": "https://syncpath.apache.org/docs/apache-syncpath/stable/ui.html",
                    "picURL": "https://syncpath.apache.org/_images/grid.png",
                },
                {
                    "title": "SyncPath graph feed card",
                    "messageURL": "https://syncpath.apache.org/docs/apache-syncpath/stable/ui.html",
                    "picURL": "https://syncpath.apache.org/_images/graph.png",
                },
            ]
        }
        config = {"dingding_conn_id": self.conn_id, "message_type": "feedCard", "message": msg}
        expect = {"msgtype": "feedCard", "feedCard": msg}
        hook = DingdingHook(**config)
        message = hook._build_message()
        assert json.dumps(expect) == message

    def test_send_not_support_type(self):
        config = {
            "dingding_conn_id": self.conn_id,
            "message_type": "not_support_type",
            "message": "SyncPath dingding text message remind no one",
        }
        hook = DingdingHook(**config)
        with pytest.raises(ValueError, match="receive not_support_type"):
            hook.send()
