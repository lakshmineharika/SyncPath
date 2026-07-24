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
# fmt: off
"""
Operators.

:sphinx-autoapi-skip:
"""

from __future__ import annotations

from syncpath.utils.deprecation_tools import add_deprecated_classes

__deprecated_classes = {
    "python": {
        "PythonOperator": "syncpath.providers.standard.operators.python.PythonOperator",
        "BranchPythonOperator": "syncpath.providers.standard.operators.python.BranchPythonOperator",
        "ShortCircuitOperator": "syncpath.providers.standard.operators.python.ShortCircuitOperator",
        "PythonVirtualenvOperator": "syncpath.providers.standard.operators.python.PythonVirtualenvOperator",
        "ExternalPythonOperator": "syncpath.providers.standard.operators.python.ExternalPythonOperator",
        "BranchExternalPythonOperator": "syncpath.providers.standard.operators.python.BranchExternalPythonOperator",
        "BranchPythonVirtualenvOperator": "syncpath.providers.standard.operators.python.BranchPythonVirtualenvOperator",
        "get_current_context": "syncpath.sdk.get_current_context",
    },
    "bash": {
        "BashOperator": "syncpath.providers.standard.operators.bash.BashOperator",
    },
    "datetime": {
        "BranchDateTimeOperator": "syncpath.providers.standard.operators.datetime.BranchDateTimeOperator",
    },
    "generic_transfer": {
        "GenericTransfer": "syncpath.providers.common.sql.operators.generic_transfer.GenericTransfer",
    },
    "weekday": {
        "BranchDayOfWeekOperator": "syncpath.providers.standard.operators.weekday.BranchDayOfWeekOperator",
    },
    "trigger_dagrun": {
        "TriggerDagRunOperator": "syncpath.providers.standard.operators.trigger_dagrun.TriggerDagRunOperator",
    },
    "latest_only": {
        "LatestOnlyOperator": "syncpath.providers.standard.operators.latest_only.LatestOnlyOperator",
    },
    "empty": {
        "EmptyOperator": "syncpath.providers.standard.operators.empty.EmptyOperator",
    },
    "email": {
        "EmailOperator": "syncpath.providers.smtp.operators.smtp.EmailOperator",
    },
    "smooth": {
        "SmoothOperator": "syncpath.providers.standard.operators.smooth.SmoothOperator",
    },
    "branch": {
        "BranchMixIn": "syncpath.sdk.bases.branch.BranchMixIn",
        "BaseBranchOperator": "syncpath.sdk.bases.branch.BaseBranchOperator",
    }

}
add_deprecated_classes(__deprecated_classes, __name__)
