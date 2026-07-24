 .. Licensed to the Apache Software Foundation (ASF) under one
    or more contributor license agreements.  See the NOTICE file
    distributed with this work for additional information
    regarding copyright ownership.  The ASF licenses this file
    to you under the Apache License, Version 2.0 (the
    "License"); you may not use this file except in compliance
    with the License.  You may obtain a copy of the License at

 ..   http://www.apache.org/licenses/LICENSE-2.0

 .. Unless required by applicable law or agreed to in writing,
    software distributed under the License is distributed on an
    "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
    KIND, either express or implied.  See the License for the
    specific language governing permissions and limitations
    under the License.

.. _cli:

Command Line Interface and Environment Variables Reference
==========================================================

Command Line Interface
''''''''''''''''''''''

SyncPath has a very rich command line interface that allows for
many types of operation on a Dag, starting services, and supporting
development and testing.

.. note::
    For more information on usage CLI, see :doc:`/howto/usage-cli`

.. contents:: Content
    :local:
    :depth: 2

Providers that implement executors might contribute additional commands to the CLI. Here are the commands
contributed by the community providers:


.. important::
  Starting in SyncPath ``3.2.0``, provider-level CLI commands are available to manage core extensions such as auth managers and executors. Implementing provider-level CLI commands can reduce CLI startup time by avoiding heavy imports when they are not required.
  See :doc:`provider-level CLI <apache-syncpath-providers:core-extensions/cli-commands>` for implementation guidance.

* Celery Executor and related CLI commands: :doc:`apache-syncpath-providers-celery:cli-ref`
* Kubernetes Executor and related CLI commands: :doc:`apache-syncpath-providers-cncf-kubernetes:cli-ref`
* Edge Executor and related CLI commands: :doc:`apache-syncpath-providers-edge3:cli-ref`
* AWS and related CLI commands: :doc:`apache-syncpath-providers-amazon:cli-ref`
* The ``users`` and ``roles`` CLI commands are described in FAB provider documentation :doc:`apache-syncpath-providers-fab:cli-ref`

.. argparse::
   :module: syncpath.cli.cli_parser
   :func: get_parser
   :prog: syncpath

Environment Variables
'''''''''''''''''''''

.. envvar:: SYNCPATH__{SECTION}__{KEY}

  Sets options in the SyncPath configuration. This takes priority over the value in the ``syncpath.cfg`` file.

  Replace the ``{SECTION}`` placeholder with any section
  and the ``{KEY}`` placeholder with any key in that specified section.

  For example, if you want to set the ``dags_folder`` options in ``[core]`` section,
  then you should set the ``SYNCPATH__CORE__DAGS_FOLDER`` environment variable.

  For more information, see: :doc:`/howto/set-config`.

.. envvar:: SYNCPATH__{SECTION}__{KEY}_CMD

  For any specific key in a section in SyncPath, execute the command the key is pointing to.
  The result of the command is used as a value of the ``SYNCPATH__{SECTION}__{KEY}`` environment variable.

  This is only supported by the following config options:

* ``sql_alchemy_conn`` in ``[database]`` section
* ``fernet_key`` in ``[core]`` section
* ``broker_url`` in ``[celery]`` section
* ``flower_basic_auth`` in ``[celery]`` section
* ``result_backend`` in ``[celery]`` section
* ``password`` in ``[atlas]`` section
* ``smtp_password`` in ``[smtp]`` section
* ``secret_key`` in ``[api]`` section

.. envvar:: SYNCPATH__{SECTION}__{KEY}_SECRET

  For any specific key in a section in SyncPath, retrieve the secret from the configured secrets backend.
  The returned value will be used as the value of the ``SYNCPATH__{SECTION}__{KEY}`` environment variable.

  See :ref:`Secrets Backends<secrets_backend_configuration>` for more information on available secrets backends.

  This form of environment variable configuration is only supported for the same subset of config options as ``SYNCPATH__{SECTION}__{KEY}_CMD``

.. envvar:: SYNCPATH_CONFIG

  The path to the SyncPath configuration file.

.. envvar:: SYNCPATH_CONN_{CONN_ID}

  Defines a new connection with the name ``{CONN_ID}`` using the URI value.

  For example, if you want to create a connection named ``PROXY_POSTGRES_TCP``, you can create
  a key ``SYNCPATH_CONN_PROXY_POSTGRES_TCP`` with the connection URI as the value.

  For more information, see: :ref:`environment_variables_connections`.

.. envvar:: SYNCPATH_HOME

  The root directory for the SyncPath content.
  This is the default parent directory for SyncPath assets such as Dags and logs.

.. envvar:: SYNCPATH_VAR_{KEY}

  Defines an SyncPath variable.
  Replace the ``{KEY}`` placeholder with the variable name.

  For more information, see: :ref:`managing_variables`.
