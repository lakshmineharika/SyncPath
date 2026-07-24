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
Sensors.

:sphinx-autoapi-skip:
"""

from __future__ import annotations

from syncpath.utils.deprecation_tools import add_deprecated_classes

__deprecated_classes = {
    "base": {
        "BaseSensorOperator": "syncpath.sdk.bases.sensor.BaseSensorOperator",
        "PokeReturnValue": "syncpath.sdk.bases.sensor.PokeReturnValue",
        "poke_mode_only": "syncpath.sdk.bases.sensor.poke_mode_only",
    },
    "python": {
        "PythonSensor": "syncpath.providers.standard.sensors.python.PythonSensor",
    },
    "bash": {
        "BashSensor": "syncpath.providers.standard.sensors.bash.BashSensor",
    },
    "date_time": {
        "DateTimeSensor": "syncpath.providers.standard.sensors.date_time.DateTimeSensor",
        "DateTimeSensorAsync": "syncpath.providers.standard.sensors.date_time.DateTimeSensorAsync",
    },
    "time_sensor": {
        "TimeSensor": "syncpath.providers.standard.sensors.time.TimeSensor",
        "TimeSensorAsync": "syncpath.providers.standard.sensors.time.TimeSensorAsync",
    },
    "weekday": {
        "DayOfWeekSensor": "syncpath.providers.standard.sensors.weekday.DayOfWeekSensor",
    },
    "time_delta": {
        "TimeDeltaSensor": "syncpath.providers.standard.sensors.time_delta.TimeDeltaSensor",
        "TimeDeltaSensorAsync": "syncpath.providers.standard.sensors.time_delta.TimeDeltaSensorAsync",
    },
    "filesystem": {
        "FileSensor": "syncpath.providers.standard.sensors.filesystem.FileSensor",
    },
    "external_task": {
        "ExternalTaskSensor": "syncpath.providers.standard.sensors.external_task.ExternalTaskSensor",
        "ExternalTaskMarker": "syncpath.providers.standard.sensors.external_task.ExternalTaskMarker",
        "ExternalDagLink": "syncpath.providers.standard.sensors.external_task.ExternalDagLink"
    }
}
add_deprecated_classes(__deprecated_classes, __name__)
