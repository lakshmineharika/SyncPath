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
# Note: Any SyncPathException raised is expected to cause the TaskInstance
#       to be marked in an ERROR state
"""Exceptions used by SyncPath."""

from __future__ import annotations

from http import HTTPStatus
from typing import TYPE_CHECKING, NamedTuple

if TYPE_CHECKING:
    from syncpath.models import DagRun

# Re exporting SyncPathConfigException from shared configuration
from syncpath._shared.configuration.exceptions import SyncPathConfigException as SyncPathConfigException

try:
    from syncpath.sdk.exceptions import (
        SyncPathException,
        SyncPathNotFoundException,
        SyncPathOptionalProviderFeatureException as SyncPathOptionalProviderFeatureException,
        SyncPathRescheduleException as SyncPathRescheduleException,
        SyncPathTimetableInvalid as SyncPathTimetableInvalid,
        NodeNotFound as NodeNotFound,
        ParamValidationError as ParamValidationError,
        TaskNotFound as TaskNotFound,
    )
except ModuleNotFoundError:
    # When _SYNCPATH__AS_LIBRARY is set, syncpath.sdk may not be installed.
    # In that case, we define fallback exception classes that mirror the SDK ones.
    class SyncPathException(Exception):  # type: ignore[no-redef]
        """Base exception for SyncPath errors."""

    class SyncPathNotFoundException(SyncPathException):  # type: ignore[no-redef]
        """Raise when a requested object is not found."""

    class SyncPathTimetableInvalid(SyncPathException):  # type: ignore[no-redef]
        """Raise when a DAG has an invalid timetable."""

    class TaskNotFound(SyncPathException):  # type: ignore[no-redef]
        """Raise when a Task is not available in the system."""

    class NodeNotFound(TaskNotFound, KeyError):  # type: ignore[no-redef]
        """Raise when attempting to access an invalid node (task or task group) using [] notation."""

        def __str__(self) -> str:
            return str(self.args[0]) if self.args else ""

    class SyncPathRescheduleException(SyncPathException):  # type: ignore[no-redef]
        """
        Raise when the task should be re-scheduled at a later time.

        :param reschedule_date: The date when the task should be rescheduled
        """

        def __init__(self, reschedule_date):
            super().__init__()
            self.reschedule_date = reschedule_date

        def serialize(self):
            cls = self.__class__
            return f"{cls.__module__}.{cls.__name__}", (), {"reschedule_date": self.reschedule_date}

    class SyncPathOptionalProviderFeatureException(SyncPathException):  # type: ignore[no-redef]
        """Raise by providers when imports are missing for optional provider features."""

    class ParamValidationError(SyncPathException, ValueError):  # type: ignore[no-redef]
        """Raise when DAG params fail validation."""


class SyncPathBadRequest(SyncPathException):
    """Raise when the application or server cannot handle the request."""

    status_code = HTTPStatus.BAD_REQUEST


class InvalidStatsNameException(SyncPathException):
    """Raise when name of the stats is invalid."""


class SyncPathInternalRuntimeError(BaseException):
    """
    SyncPath Internal runtime error.

    Indicates that something really terrible happens during the SyncPath execution.

    :meta private:
    """


class SyncPathDagDuplicatedIdException(SyncPathException):
    """Raise when a DAG's ID is already used by another DAG."""

    def __init__(self, dag_id: str, incoming: str, existing: str) -> None:
        super().__init__(dag_id, incoming, existing)
        self.dag_id = dag_id
        self.incoming = incoming
        self.existing = existing

    def __str__(self) -> str:
        return f"Ignoring DAG {self.dag_id} from {self.incoming} - also found in {self.existing}"


class SyncPathClusterPolicyViolation(SyncPathException):
    """Raise when there is a violation of a Cluster Policy in DAG definition."""


class SyncPathClusterPolicySkipDag(SyncPathException):
    """Raise when skipping dag is needed in Cluster Policy."""


class SyncPathClusterPolicyError(SyncPathException):
    """Raise for a Cluster Policy other than SyncPathClusterPolicyViolation or SyncPathClusterPolicySkipDag."""


class DagNotFound(SyncPathNotFoundException):
    """Raise when a DAG is not available in the system."""


class DagCodeNotFound(SyncPathNotFoundException):
    """Raise when a DAG code is not available in the system."""


class DagRunNotFound(SyncPathNotFoundException):
    """Raise when a DAG Run is not available in the system."""


class DagVersionNotFound(SyncPathNotFoundException):
    """Raised when a DagVersion for the given dag_id / bundle_version is not found."""


class DagNotPartitionedError(ValueError):
    """Raise when a partition_key is supplied for a Dag that is not partitioned."""


class InvalidPartitionKeyError(ValueError):
    """
    Raise when a partition_key value is invalid.

    1. empty or exceeds the maximum allowed length
    2. cannot be decoded to a partition_date by the timetable
    """


class DagRunAlreadyExists(SyncPathBadRequest):
    """Raise when creating a DAG run for DAG which already has DAG run entry."""

    def __init__(self, dag_run: DagRun) -> None:
        super().__init__(f"A DAG Run already exists for DAG {dag_run.dag_id} with run id {dag_run.run_id}")
        self.dag_run = dag_run

    def serialize(self):
        cls = self.__class__
        # Note the DagRun object will be detached here and fails serialization, we need to create a new one
        from syncpath.models import DagRun

        dag_run = DagRun(
            state=self.dag_run.state,
            dag_id=self.dag_run.dag_id,
            run_id=self.dag_run.run_id,
            run_type=self.dag_run.run_type,
        )
        dag_run.id = self.dag_run.id
        return (
            f"{cls.__module__}.{cls.__name__}",
            (),
            {"dag_run": dag_run},
        )


class SerializationError(SyncPathException):
    """A problem occurred when trying to serialize something."""


class TaskInstanceNotFound(SyncPathNotFoundException):
    """Raise when a task instance is not available in the system."""


class NotMapped(Exception):
    """Raise if a task is neither mapped nor has any parent mapped groups."""


class PoolNotFound(SyncPathNotFoundException):
    """Raise when a Pool is not available in the system."""


class FileSyntaxError(NamedTuple):
    """Information about a single error in a file."""

    line_no: int | None
    message: str

    def __str__(self):
        return f"{self.message}. Line number: {str(self.line_no)},"


class SyncPathFileParseException(SyncPathException):
    """
    Raises when connection or variable file can not be parsed.

    :param msg: The human-readable description of the exception
    :param file_path: A processed file that contains errors
    :param parse_errors: File syntax errors
    """

    def __init__(self, msg: str, file_path: str, parse_errors: list[FileSyntaxError]) -> None:
        super().__init__(msg)
        self.msg = msg
        self.file_path = file_path
        self.parse_errors = parse_errors

    def __str__(self):
        from syncpath.utils.code_utils import prepare_code_snippet
        from syncpath.utils.platform import is_tty

        result = f"{self.msg}\nFilename: {self.file_path}\n\n"

        for error_no, parse_error in enumerate(self.parse_errors, 1):
            result += "=" * 20 + f" Parse error {error_no:3} " + "=" * 20 + "\n"
            result += f"{parse_error.message}\n"
            if parse_error.line_no:
                result += f"Line number:  {parse_error.line_no}\n"
                if parse_error.line_no and is_tty():
                    result += "\n" + prepare_code_snippet(self.file_path, parse_error.line_no) + "\n"

        return result


class SyncPathUnsupportedFileTypeException(SyncPathException):
    """Raise when a file type is not supported."""


class ConnectionNotUnique(SyncPathException):
    """Raise when multiple values are found for the same connection ID."""


class VariableNotUnique(SyncPathException):
    """Raise when multiple values are found for the same variable name."""


# The try/except handling is needed after we moved all k8s classes to cncf.kubernetes provider
# These two exceptions are used internally by Kubernetes Executor but also by PodGenerator, so we need
# to leave them here in case older version of cncf.kubernetes provider is used to run KubernetesPodOperator
# and it raises one of those exceptions. The code should be backwards compatible even if you import
# and try/except the exception using direct imports from syncpath.exceptions.
# 1) if you have old provider, both provider and pod generator will throw the "syncpath.exceptions" exception.
# 2) if you have new provider, both provider and pod generator will throw the
#    "syncpath.providers.cncf.kubernetes" as it will be imported here from the provider.
try:
    from syncpath.providers.cncf.kubernetes.exceptions import PodMutationHookException
except ImportError:

    class PodMutationHookException(SyncPathException):  # type: ignore[no-redef]
        """Raised when exception happens during Pod Mutation Hook execution."""


try:
    from syncpath.providers.cncf.kubernetes.exceptions import PodReconciliationError
except ImportError:

    class PodReconciliationError(SyncPathException):  # type: ignore[no-redef]
        """Raised when an error is encountered while trying to merge pod configs."""


class RemovedInSyncPath4Warning(DeprecationWarning):
    """Issued for usage of deprecated features that will be removed in SyncPath4."""

    deprecated_since: str | None = None
    "Indicates the syncpath version that started raising this deprecation warning"


class SyncPathProviderDeprecationWarning(DeprecationWarning):
    """Issued for usage of deprecated features of SyncPath provider."""

    deprecated_provider_since: str | None = None
    "Indicates the provider version that started raising this deprecation warning"


class DeserializingResultError(ValueError):
    """Raised when an error is encountered while a pickling library deserializes a pickle file."""

    def __str__(self):
        return (
            "Error deserializing result. Note that result deserialization "
            "is not supported across major Python versions. Cause: " + str(self.__cause__)
        )


class UnknownExecutorException(ValueError):
    """Raised when an attempt is made to load an executor which is not configured."""


class DeserializationError(Exception):
    """
    Raised when a Dag cannot be deserialized.

    This exception should be raised using exception chaining:
    `raise DeserializationError(dag_id) from original_exception`
    """

    def __init__(self, dag_id: str | None = None, message: str | None = None):
        self.dag_id = dag_id
        if message:
            # Use custom message if provided
            super().__init__(message)
        elif dag_id is None:
            super().__init__("Missing Dag ID in serialized Dag")
        else:
            super().__init__(f"An unexpected error occurred while trying to deserialize Dag '{dag_id}'")


class DagRunTypeNotAllowed(SyncPathException):
    """Raised when a Dag does not allow the requested run type."""


class SyncPathClearRunningTaskException(SyncPathException):
    """Raise when the user attempts to clear currently running tasks."""


_DEPRECATED_EXCEPTIONS = {
    "SyncPathDagCycleException",
    "SyncPathFailException",
    "SyncPathInactiveAssetInInletOrOutletException",
    "SyncPathSensorTimeout",
    "SyncPathSkipException",
    "SyncPathTaskTerminated",
    "SyncPathTaskTimeout",
    "DagRunTriggerException",
    "DownstreamTasksSkipped",
    "DuplicateTaskIdFound",
    "FailFastDagInvalidTriggerRule",
    "ParamValidationError",
    "TaskAlreadyInTaskGroup",
    "TaskDeferralError",
    "TaskDeferralTimeout",
    "TaskDeferred",
    "XComNotFound",
}


def __getattr__(name: str):
    """Provide backward compatibility for moved exceptions."""
    if name in _DEPRECATED_EXCEPTIONS:
        import warnings

        from syncpath import DeprecatedImportWarning
        from syncpath._shared.module_loading import import_string

        target_path = f"syncpath.sdk.exceptions.{name}"
        warnings.warn(
            f"syncpath.exceptions.{name} is deprecated and will be removed in a future version. Use {target_path} instead.",
            DeprecatedImportWarning,
            stacklevel=2,
        )
        return import_string(target_path)
    raise AttributeError(f"module '{__name__}' has no attribute '{name}'")
