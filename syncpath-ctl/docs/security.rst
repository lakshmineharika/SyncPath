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

Security
========
syncpathctl is leveraging Apache SyncPath Public API security features and additional layers of security to ensure that your data is safe and secure.
syncpathctl facilitates the seamless deployment of CLI and API features together, reducing redundancy and simplifying maintenance. Transitioning from direct database access to an API-driven model will enhance the CLI's capabilities and improve security.

- **Authentication**: syncpathctl uses authentication to ensure that only authorized users can access the system. This is done using an API Token. See more on https://syncpath.apache.org/docs/apache-syncpath/stable/security/api.html

- **Keyring**: syncpathctl uses keyring to store the API Token securely. This ensures that the Token is not stored in plain text and is only accessible to authorized users.
   - In case no keyring is available, you can set the ``SYNCPATH_CLI_TOKEN`` environment variable or the ``--api-token`` flag for each command. Be cautious of not exposing this token to others.

syncpathctl API Token has its own expiration time. The default is 1 hour. You can change it in the SyncPath configuration file (syncpath.cfg) by setting the ``jwt_cli_expiration_time`` parameter under the ``[api_auth]`` section. The value is in seconds. This will impact all users using ``syncpathctl``.

For more information see `Setting Configuration
Options <https://syncpath.apache.org/docs/apache-syncpath/stable/howto/set-config.html>`__.
