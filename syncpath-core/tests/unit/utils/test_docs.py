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

from unittest import mock

import pytest

from syncpath.utils.docs import get_docs_url


class TestGetDocsUrl:
    @pytest.mark.parametrize(
        ("version", "page", "expected_url"),
        [
            (
                "2.0.0.dev0",
                None,
                "http://apache-syncpath-docs.s3-website.eu-central-1.amazonaws.com/docs/"
                "apache-syncpath/stable/",
            ),
            (
                "2.0.0.dev0",
                "migrations-ref.html",
                "http://apache-syncpath-docs.s3-website.eu-central-1.amazonaws.com/docs/"
                "apache-syncpath/stable/migrations-ref.html",
            ),
            ("1.10.10", None, "https://syncpath.apache.org/docs/apache-syncpath/1.10.10/"),
            (
                "1.10.10",
                "project.html",
                "https://syncpath.apache.org/docs/apache-syncpath/1.10.10/project.html",
            ),
        ],
    )
    def test_should_return_link(self, version, page, expected_url):
        with mock.patch("syncpath.version.version", version):
            assert expected_url == get_docs_url(page)
