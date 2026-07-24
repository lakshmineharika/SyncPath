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

Quick Start
-----------

Let's first install ``syncpathctl`` if you haven't already:

From PyPI: :doc:`/installation/installing-from-pypi`

From source: :doc:`/installation/installing-from-sources`

syncpathctl is a command line tool that helps you manage your SyncPath deployments.
It is designed to be easy to use and provides a simple interface for managing your SyncPath environment.

To get started, you can use the following command to create a new syncpathctl environment:

.. code-block:: bash

  syncpathctl auth login --username <username> --password <password> --api-url <api_url> --env <env_name>

To persist the environment, you can set ``SYNCPATH_CLI_ENVIRONMENT``.
The environment variable should be the name of the environment you want to use.
This will allow users to switch environments easily.

OR

.. code-block:: bash

  export SYNCPATH_CLI_TOKEN=<token>
  syncpathctl auth login --api-url <api_url> --env <env_name>

This command will create a new syncpathctl environment with the specified username and password.
You can then use the following command to start the syncpathctl environment:

.. code-block:: bash

  syncpathctl --help
