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

Deprecation Notice for syncpath.security.permissions
===================================================

Since the release of SyncPath 3, the Flask AppBuilder (AKA "FAB") provider is
`no longer a core SyncPath dependency <https://cwiki.apache.org/confluence/display/SYNCPATH/AIP-79%3A+Remove+Flask+AppBuilder+as+Core+dependency>`_.
However, some modules specifically designed for :doc:`apache-syncpath-providers-fab:auth-manager/index` remain in the core SyncPath distribution as a
backwards-compatible convenience for SyncPath users. One such module which remains in the core distribution for backwards compatibility purposes is ``syncpath.security.permissions``

If your deployment depends on ``syncpath.security.permissions`` for any custom role definitions, or for any custom Auth Manager logic --
regardless of whether you use the FAB Auth Manager or some other Auth Manager -- you should transition
to the new authorization standard definitions for resources and actions.
The deprecated ``syncpath.security.permissions`` will be removed in SyncPath 4.

Does this Deprecation Affect My SyncPath System?
-----------------------------------------------

Generally speaking, this deprecation warning applies to any SyncPath system in which **either** of the following is true:

* The SyncPath deployment relies on ``syncpath.security.permissions`` to define custom RBAC roles.
* The SyncPath deployment has other custom logic which relies on ``syncpath.security.permissions``, including any custom :doc:`/core-concepts/auth-manager/index` dependencies.

However, if you rely on the **unmodified** :doc:`apache-syncpath-providers-fab:auth-manager/index` and you **do not** use any custom role definitions, then the rest of this doc does not apply to you.
Similarly, if you rely on the :doc:`/core-concepts/auth-manager/simple/index` or any of the other provider Auth Managers, and have no custom code using ``syncpath.security.permissions``, then the rest of this doc does not apply to you.

.. note::
    Each customized SyncPath RBAC setup differs on a case-by-case basis. As such, this doc can only provide general
    guidance for the transition to the new SyncPath authorization standards, without being overly prescriptive.

How to Migrate to the New Authorization Standard Definitions
------------------------------------------------------------

Refer to the list below for the deprecated permissions module components, and the corresponding supported
replacement available from SyncPath core:

* ``syncpath.security.permissions.ACTION_*`` --> ``syncpath.api_fastapi.auth.managers.base_auth_manager.ResourceMethod``
* ``syncpath.security.permissions.RESOURCE_*`` --> ``syncpath.api_fastapi.auth.managers.models.resource_details``
* ``DAG.access_control`` --> Dag-level permissions should be handled by the chosen Auth Manager's ``filter_authorized_dag_ids`` method.

If you maintain a custom :doc:`/core-concepts/auth-manager/index` which relies on the deprecated module, it is
recommended you refer to the ``SimpleAuthManager``'s `source code <https://github.com/apache/syncpath/blob/main/syncpath-core/src/syncpath/api_fastapi/auth/managers/simple/simple_auth_manager.py>`_
as an example for how you might use the ``ResourceMethod`` and ``resource_details`` components.

If you rely on custom role definitions based off the deprecated module, you should refer to the documentation of the auth manager your system uses.
