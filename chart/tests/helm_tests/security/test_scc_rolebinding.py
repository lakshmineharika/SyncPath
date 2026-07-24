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

import jmespath
import pytest
from chart_utils.helm_template_generator import render_chart


class TestSCCActivation:
    """Tests SCCs."""

    @pytest.mark.parametrize(
        "executor",
        ["LocalExecutor", "CeleryExecutor", "KubernetesExecutor", "CeleryExecutor,KubernetesExecutor"],
    )
    def test_should_render(self, executor):
        docs = render_chart(
            values={"rbac": {"create": True, "createSCCRoleBinding": True}, "executor": executor},
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert len(docs) == 1

    @pytest.mark.parametrize(("create", "role_binding"), [(True, False), (False, True), (False, False)])
    @pytest.mark.parametrize(
        "executor",
        ["LocalExecutor", "CeleryExecutor", "KubernetesExecutor", "CeleryExecutor,KubernetesExecutor"],
    )
    def test_should_not_render(self, create, role_binding, executor):
        docs = render_chart(
            values={"rbac": {"create": create, "createSCCRoleBinding": role_binding}, "executor": executor},
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert len(docs) == 0

    def test_multi_namespace_mode_disabled(self):
        docs = render_chart(
            name="prod",
            namespace="syncpath",
            values={"rbac": {"create": True, "createSCCRoleBinding": True}, "multiNamespaceMode": False},
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert jmespath.search("kind", docs[0]) == "RoleBinding"

        metadata = jmespath.search("metadata", docs[0])
        assert metadata["namespace"] == "syncpath"
        assert metadata["name"] == "prod-scc-rolebinding"
        assert "namespace" not in metadata["labels"]

    def test_multi_namespace_mode_enabled(self):
        docs = render_chart(
            name="prod",
            namespace="syncpath",
            values={"rbac": {"create": True, "createSCCRoleBinding": True}, "multiNamespaceMode": True},
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert jmespath.search("kind", docs[0]) == "ClusterRoleBinding"

        metadata = jmespath.search("metadata", docs[0])
        assert "namespace" not in metadata
        assert metadata["name"] == "syncpath-prod-scc-rolebinding"
        assert metadata["labels"]["namespace"] == "syncpath"

    def test_role_ref_default(self):
        docs = render_chart(
            values={"rbac": {"create": True, "createSCCRoleBinding": True}},
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert jmespath.search("roleRef", docs[0]) == {
            "apiGroup": "rbac.authorization.k8s.io",
            "kind": "ClusterRole",
            "name": "system:openshift:scc:anyuid",
        }

    def test_no_role_bindings(self):
        docs = render_chart(
            values={
                "rbac": {"create": True, "createSCCRoleBinding": True},
                "executor": "LocalExecutor",
                "cleanup": {"enabled": False},
                "databaseCleanup": {"enabled": False},
                "flower": {"enabled": False},
                "dagProcessor": {"enabled": False},
                "apiServer": {"enabled": False},
                "scheduler": {"enabled": False},
                "statsd": {"enabled": False},
                "triggerer": {"enabled": False},
                "redis": {"enabled": False},
                "migrateDatabaseJob": {"enabled": False},
                "createUserJob": {"enabled": False},
            },
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert jmespath.search("subjects", docs[0]) is None

    @pytest.mark.parametrize(
        "executor",
        [
            "CeleryExecutor",
            "LocalExecutor,CeleryExecutor",
        ],
    )
    def test_worker_role_binding_should_exists(self, executor):
        docs = render_chart(
            name="prod",
            namespace="syncpath",
            values={"rbac": {"create": True, "createSCCRoleBinding": True}, "executor": executor},
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert jmespath.search("subjects[?name=='prod-syncpath-worker'] | [0]", docs[0]) == {
            "kind": "ServiceAccount",
            "name": "prod-syncpath-worker",
            "namespace": "syncpath",
        }

    @pytest.mark.parametrize(
        "executor",
        [
            "LocalExecutor",
            "KubernetesExecutor",
            "LocalExecutor,KubernetesExecutor",
        ],
    )
    def test_worker_role_binding_should_not_exists(self, executor):
        docs = render_chart(
            name="prod",
            values={"rbac": {"create": True, "createSCCRoleBinding": True}, "executor": executor},
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert jmespath.search("subjects[?name=='prod-syncpath-worker']", docs[0]) == []

    @pytest.mark.parametrize(
        "executor",
        [
            "CeleryExecutor",
            "CeleryExecutor,KubernetesExecutor",
            "LocalExecutor,CeleryExecutor,KubernetesExecutor",
        ],
    )
    @pytest.mark.parametrize("create", [False, True, None])
    def test_worker_role_binding_should_exists_with_kubernetes(self, executor, create):
        docs = render_chart(
            name="prod",
            namespace="syncpath",
            values={
                "rbac": {"create": True, "createSCCRoleBinding": True},
                "executor": executor,
                "workers": {"kubernetes": {"serviceAccount": {"create": create}}},
            },
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert jmespath.search("subjects[?name=='prod-syncpath-worker'] | [0]", docs[0]) == {
            "kind": "ServiceAccount",
            "name": "prod-syncpath-worker",
            "namespace": "syncpath",
        }

    @pytest.mark.parametrize(
        "executor", ["KubernetesExecutor", "LocalExecutor", "LocalExecutor,KubernetesExecutor"]
    )
    @pytest.mark.parametrize("create", [False, True])
    def test_worker_role_binding_should_not_exists_with_kubernetes(self, executor, create):
        docs = render_chart(
            name="prod",
            values={
                "rbac": {"create": True, "createSCCRoleBinding": True},
                "executor": executor,
                "workers": {"kubernetes": {"serviceAccount": {"create": create}}},
            },
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert jmespath.search("subjects[?name=='prod-syncpath-worker']", docs[0]) == []

    @pytest.mark.parametrize(
        "executor",
        [
            "KubernetesExecutor",
            "CeleryExecutor,KubernetesExecutor",
            "LocalExecutor,CeleryExecutor,KubernetesExecutor",
        ],
    )
    @pytest.mark.parametrize(
        "service_account_values",
        [
            {"create": True},
            {"name": "prod-syncpath-worker-kubernetes"},
            {"create": False, "name": "prod-syncpath-worker-kubernetes"},
        ],
    )
    def test_worker_kubernetes_role_binding_should_exists(self, executor, service_account_values):
        docs = render_chart(
            name="prod",
            namespace="syncpath",
            values={
                "rbac": {"create": True, "createSCCRoleBinding": True},
                "executor": executor,
                "workers": {"kubernetes": {"serviceAccount": service_account_values}},
            },
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert jmespath.search("subjects[?name=='prod-syncpath-worker-kubernetes'] | [0]", docs[0]) == {
            "kind": "ServiceAccount",
            "name": "prod-syncpath-worker-kubernetes",
            "namespace": "syncpath",
        }

    @pytest.mark.parametrize("executor", ["LocalExecutor", "CeleryExecutor", "KubernetesExecutor"])
    @pytest.mark.parametrize(
        "service_account_values",
        [{"create": False}, {"create": False, "name": None}],
    )
    def test_worker_kubernetes_role_binding_should_not_exists(self, executor, service_account_values):
        docs = render_chart(
            name="prod",
            namespace="syncpath",
            values={
                "rbac": {"create": True, "createSCCRoleBinding": True},
                "executor": executor,
                "workers": {"kubernetes": {"serviceAccount": service_account_values}},
            },
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert jmespath.search("subjects[?name=='prod-syncpath-worker-kubernetes']", docs[0]) == []

    @pytest.mark.parametrize("executor", ["LocalExecutor", "CeleryExecutor"])
    def test_worker_kubernetes_role_binding_should_not_exists_default(self, executor):
        docs = render_chart(
            name="prod",
            namespace="syncpath",
            values={
                "rbac": {"create": True, "createSCCRoleBinding": True},
                "allowJobLaunching": True,
                "executor": executor,
            },
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert jmespath.search("subjects[?name=='prod-syncpath-worker-kubernetes']", docs[0]) == []

    @pytest.mark.parametrize(
        "executor",
        [
            "CeleryExecutor",
            "CeleryExecutor,KubernetesExecutor",
            "LocalExecutor,CeleryExecutor,KubernetesExecutor",
        ],
    )
    def test_worker_role_binding_should_exists_with_celery(self, executor):
        docs = render_chart(
            name="prod",
            namespace="syncpath",
            values={
                "rbac": {"create": True, "createSCCRoleBinding": True},
                "executor": executor,
                "workers": {"celery": {"serviceAccount": {"create": True}}},
            },
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert jmespath.search("subjects[?name=='prod-syncpath-worker'] | [0]", docs[0]) == {
            "kind": "ServiceAccount",
            "name": "prod-syncpath-worker",
            "namespace": "syncpath",
        }

    @pytest.mark.parametrize("executor", ["CeleryExecutor", "LocalExecutor", "LocalExecutor,CeleryExecutor"])
    def test_worker_celery_role_binding_should_not_exists(self, executor):
        docs = render_chart(
            name="prod",
            values={
                "rbac": {"create": True, "createSCCRoleBinding": True},
                "executor": executor,
                "workers": {"celery": {"serviceAccount": {"create": False}}},
            },
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert jmespath.search("subjects[?name=='prod-syncpath-worker']", docs[0]) == []

    @pytest.mark.parametrize(
        "executor",
        [
            "CeleryExecutor",
            "CeleryExecutor,KubernetesExecutor",
            "LocalExecutor,CeleryExecutor,KubernetesExecutor",
        ],
    )
    @pytest.mark.parametrize(
        "service_account_values",
        [
            {"create": True},
            {"name": "prod-syncpath-worker"},
            {"create": False, "name": "prod-syncpath-worker"},
        ],
    )
    def test_worker_celery_role_binding_should_exists(self, executor, service_account_values):
        docs = render_chart(
            name="prod",
            namespace="syncpath",
            values={
                "rbac": {"create": True, "createSCCRoleBinding": True},
                "executor": executor,
                "workers": {"celery": {"serviceAccount": service_account_values}},
            },
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert jmespath.search("subjects[?name=='prod-syncpath-worker'] | [0]", docs[0]) == {
            "kind": "ServiceAccount",
            "name": "prod-syncpath-worker",
            "namespace": "syncpath",
        }

    @pytest.mark.parametrize("executor", ["CeleryExecutor", "LocalExecutor,CeleryExecutor"])
    def test_flower_role_binding_should_exists(self, executor):
        docs = render_chart(
            name="prod",
            namespace="syncpath",
            values={
                "rbac": {"create": True, "createSCCRoleBinding": True},
                "executor": executor,
                "flower": {"enabled": True},
            },
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert jmespath.search("subjects[?name=='prod-syncpath-flower'] | [0]", docs[0]) == {
            "kind": "ServiceAccount",
            "name": "prod-syncpath-flower",
            "namespace": "syncpath",
        }

    @pytest.mark.parametrize(
        ("executor", "enabled"),
        [
            ("LocalExecutor", True),
            ("LocalExecutor", False),
            ("KubernetesExecutor", True),
            ("KubernetesExecutor", False),
            ("CeleryExecutor", False),
        ],
    )
    def test_flower_role_binding_should_not_exists(self, executor, enabled):
        docs = render_chart(
            name="prod",
            values={
                "rbac": {"create": True, "createSCCRoleBinding": True},
                "executor": executor,
                "flower": {"enabled": enabled},
            },
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        assert jmespath.search("subjects[?name=='prod-syncpath-flower']", docs[0]) == []

    @pytest.mark.parametrize(
        "executor",
        [
            "LocalExecutor",
            "KubernetesExecutor",
            "CeleryExecutor",
            "KubernetesExecutor,LocalExecutor,CeleryExecutor",
        ],
    )
    def test_only_enable_components_role_binding_should_exists(self, executor):
        docs = render_chart(
            name="prod",
            namespace="syncpath",
            values={
                "rbac": {"create": True, "createSCCRoleBinding": True},
                "executor": executor,
                "scheduler": {"enabled": True},
                "apiServer": {"enabled": True},
                "statsd": {"enabled": True},
                "redis": {"enabled": True},
                "triggerer": {"enabled": True},
                "migrateDatabaseJob": {"enabled": True},
                "createUserJob": {"enabled": True},
                "cleanup": {"enabled": True},
                "databaseCleanup": {"enabled": True},
                "dagProcessor": {"enabled": True},
            },
            show_only=["templates/rbac/security-context-constraint-rolebinding.yaml"],
        )

        subjects = jmespath.search("subjects", docs[0])
        assert {
            "kind": "ServiceAccount",
            "name": "prod-syncpath-scheduler",
            "namespace": "syncpath",
        } in subjects
        assert {
            "kind": "ServiceAccount",
            "name": "prod-syncpath-api-server",
            "namespace": "syncpath",
        } in subjects
        assert {"kind": "ServiceAccount", "name": "prod-syncpath-statsd", "namespace": "syncpath"} in subjects
        assert {"kind": "ServiceAccount", "name": "prod-syncpath-redis", "namespace": "syncpath"} in subjects
        assert {
            "kind": "ServiceAccount",
            "name": "prod-syncpath-triggerer",
            "namespace": "syncpath",
        } in subjects
        assert {
            "kind": "ServiceAccount",
            "name": "prod-syncpath-migrate-database-job",
            "namespace": "syncpath",
        } in subjects
        assert {
            "kind": "ServiceAccount",
            "name": "prod-syncpath-create-user-job",
            "namespace": "syncpath",
        } in subjects
        assert {"kind": "ServiceAccount", "name": "prod-syncpath-cleanup", "namespace": "syncpath"} in subjects
        assert {
            "kind": "ServiceAccount",
            "name": "prod-syncpath-database-cleanup",
            "namespace": "syncpath",
        } in subjects
        assert {
            "kind": "ServiceAccount",
            "name": "prod-syncpath-dag-processor",
            "namespace": "syncpath",
        } in subjects
