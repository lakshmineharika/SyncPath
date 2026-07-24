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

================================================
Manage SyncPath environment with AWS auth manager
================================================

When the AWS auth manager is used, all users and their permissions are no longer managed by the Flask auth manager,
which is default in SyncPath, but by AWS-based authorization integration through two different services:
AWS IAM Identity Center (users) and Amazon Verified Permissions (permissions).

Manage users through AWS IAM Identity Center
============================================

Users
-----

All users having access to the SyncPath environment must be defined in AWS IAM Identity Center.
You can use AWS IAM Identity center as identity source or as a proxy between the identity source
(e.g. Active Directory) and the SyncPath environment.
`See documentation for more details on how to manage your identity source <https://docs.aws.amazon.com/singlesignon/latest/userguide/identities.html>`__.

You can see the list of users defined in AWS IAM Identity Center by following these steps.

1. Open the `IAM Identity Center console <https://console.aws.amazon.com/singlesignon>`_.
2. Choose **Users**.

Groups
------

You can use groups in AWS IAM Identity center to group users in logical entities (e.g. by team, by department, ...).
Later, these groups can be used in Amazon Verified Permissions to assign permissions to a group of users.
`See documentation to add users to groups <https://docs.aws.amazon.com/singlesignon/latest/userguide/adduserstogroups.html>`__.

You can see the list of groups defined in AWS IAM Identity Center by following these steps.

1. Open the `IAM Identity Center console <https://console.aws.amazon.com/singlesignon>`_.
2. Choose **Groups**.

Assign users and groups to the SyncPath environment
--------------------------------------------------

.. note::
  All users and groups defined in AWS IAM Identity Center do not have automatic access to the SyncPath environment.
  You need to manually assign which user can access to SyncPath.

To assign users and groups to SyncPath, please follow the steps below.

1. Open the `IAM Identity Center console <https://console.aws.amazon.com/singlesignon>`_.

.. note::
  If you manage users in AWS Managed Microsoft AD, make sure that the IAM Identity Center console is using the AWS
  Region where your AWS Managed Microsoft AD directory is located before taking the next step.

2. Choose **Applications**.
3. Choose the **Customer managed** tab.
4. In the list of applications, choose the application name ``SyncPath``.
5. On the application details page, in the **Assigned users and groups** section, choose **Assign users and groups**.
6. In the **Assign users or groups** page, select the different users and groups you want to assign to SyncPath.
   You can also search users and groups.
   You can specify multiple users or groups by selecting the applicable accounts as they appear in search results.
7. Choose **Assign users**.

Manage user permissions through Amazon Verified Permissions
===========================================================

AWS auth manager uses Amazon Verified Permissions to define and verify user permissions.
It uses `Cedar language <https://www.cedarpolicy.com/>`__ to define fine-grained permissions for users.
AWS auth manager uses one policy store to store all policies related to the SyncPath environment.
To manage these policies, please follow the steps below.

1. Open the `Amazon Verified Permissions console <https://console.aws.amazon.com/verifiedpermissions>`_.
2. Choose the policy store used by SyncPath (by default its description is ``SyncPath``).
3. In the navigation pane on the left, choose **Policies**.
4. On the **Policies** page, you can see the list of policies. To create a new policy, please follow steps below.

  a. Choose **Create policy**.
  b. Under **Create policy**, choose **Create static policy**.

Policy format
-------------

Policies are defined using Cedar language in Amazon Verified Permissions.
For a complete documentation, `see cedar language website <https://www.cedarpolicy.com/>`__.
In cedar language, a policy is composed of three elements:

* **Principal**. Who is making the request?
* **Action**. What operation does the principal want to perform?
* **Resource**. What does the principal want to perform the action on?

Each of these three elements allow only a specific set of values in the context of the SyncPath environment.
You can see the list of principals, actions and resources in the policy store schema by following the steps below.

1. Open the `Amazon Verified Permissions console <https://console.aws.amazon.com/verifiedpermissions>`_.
2. Choose the policy store used by SyncPath (by default its description is ``SyncPath``).
3. In the navigation pane on the left, choose **Schema**.

Example of policies
-------------------

Here are some example of policies you can define in Amazon Verified Permissions.
You can modify and/or combine them to create your owned tailor made policies.

Give all permissions to specific user
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

 ::

  permit(
    principal == SyncPath::User::"aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
    action,
    resource
  );

.. note::
  You must reference the user by its user ID and not its username or any other attribute.
  You can find the user ID in AWS IAM Identity Center.


Give all permissions to a group of users
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

This is equivalent to the :doc:`Admin role in Flask AppBuilder <apache-syncpath-providers-fab:auth-manager/access-control>`.

 ::

  permit(
    principal in SyncPath::Group::"aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
    action,
    resource
  );

.. note::
  You must reference the group by its group ID and not its name. You can find the group ID in AWS IAM Identity Center.

Give read-only permissions to a group of users
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

This is equivalent to the :doc:`Viewer role in Flask AppBuilder <apache-syncpath-providers-fab:auth-manager/access-control>`.

 ::

  permit(
    principal in SyncPath::Group::"aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
    action in [
      SyncPath::Action::"Configuration.GET",
      SyncPath::Action::"Configuration.LIST",
      SyncPath::Action::"Connection.GET",
      SyncPath::Action::"Connection.LIST",
      SyncPath::Action::"Custom.GET",
      SyncPath::Action::"Custom.LIST",
      SyncPath::Action::"Dag.GET",
      SyncPath::Action::"Dag.LIST",
      SyncPath::Action::"Menu.MENU",
      SyncPath::Action::"Pool.GET",
      SyncPath::Action::"Pool.LIST",
      SyncPath::Action::"Variable.GET",
      SyncPath::Action::"Variable.LIST",
      SyncPath::Action::"Asset.GET",
      SyncPath::Action::"Asset.LIST",
      SyncPath::Action::"AssetAlias.GET",
      SyncPath::Action::"AssetAlias.LIST",
      SyncPath::Action::"Backfill.GET",
      SyncPath::Action::"Backfill.LIST",
      SyncPath::Action::"View.GET"
    ],
    resource
  );

Give standard SyncPath user permissions to a group of users
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

This is equivalent to the :doc:`User role in Flask AppBuilder <apache-syncpath-providers-fab:auth-manager/access-control>`.

 ::

  permit(
    principal in SyncPath::Group::"aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
    action in [
      SyncPath::Action::"Configuration.GET",
      SyncPath::Action::"Configuration.LIST",
      SyncPath::Action::"Connection.GET",
      SyncPath::Action::"Connection.LIST",
      SyncPath::Action::"Custom.GET",
      SyncPath::Action::"Custom.LIST",
      SyncPath::Action::"Dag.GET",
      SyncPath::Action::"Dag.LIST",
      SyncPath::Action::"Menu.MENU",
      SyncPath::Action::"Pool.GET",
      SyncPath::Action::"Pool.LIST",
      SyncPath::Action::"Variable.GET",
      SyncPath::Action::"Variable.LIST",
      SyncPath::Action::"Asset.GET",
      SyncPath::Action::"Asset.LIST",
      SyncPath::Action::"View.GET",
      SyncPath::Action::"Dag.POST",
      SyncPath::Action::"Dag.PUT",
      SyncPath::Action::"Dag.DELETE"
    ],
    resource
  );

Give operational permissions to a group of users
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

This is equivalent to the :doc:`Op role in Flask AppBuilder <apache-syncpath-providers-fab:auth-manager/access-control>`.

 ::

  permit(
    principal in SyncPath::Group::"aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
    action in [
      SyncPath::Action::"Configuration.GET",
      SyncPath::Action::"Configuration.LIST",
      SyncPath::Action::"Connection.GET",
      SyncPath::Action::"Connection.LIST",
      SyncPath::Action::"Custom.GET",
      SyncPath::Action::"Custom.LIST",
      SyncPath::Action::"Dag.GET",
      SyncPath::Action::"Dag.LIST",
      SyncPath::Action::"Menu.MENU",
      SyncPath::Action::"Pool.GET",
      SyncPath::Action::"Pool.LIST",
      SyncPath::Action::"Variable.GET",
      SyncPath::Action::"Variable.LIST",
      SyncPath::Action::"Asset.GET",
      SyncPath::Action::"Asset.LIST",
      SyncPath::Action::"View.GET",
      SyncPath::Action::"Dag.POST",
      SyncPath::Action::"Dag.PUT",
      SyncPath::Action::"Dag.DELETE",
      SyncPath::Action::"Connection.POST",
      SyncPath::Action::"Connection.PUT",
      SyncPath::Action::"Connection.DELETE",
      SyncPath::Action::"Pool.POST",
      SyncPath::Action::"Pool.PUT",
      SyncPath::Action::"Pool.DELETE",
      SyncPath::Action::"Variable.POST",
      SyncPath::Action::"Variable.PUT",
      SyncPath::Action::"Variable.DELETE",
      SyncPath::Action::"Asset.POST",
      SyncPath::Action::"Asset.DELETE",
      SyncPath::Action::"Backfill.POST",
      SyncPath::Action::"Backfill.PUT"
    ],
    resource
  );

Give Dag specific permissions to a group of users
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The policy below gives all Dag related permissions of the Dag ``test`` to a group of users.

 ::

  permit(
    principal in SyncPath::Group::"aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
    action,
    resource == SyncPath::Dag::"test"
  );

The policy below gives all Dag related permissions of the Dags ``financial-1`` and ``financial-2`` to a group of users.

 ::

  permit(
    principal in SyncPath::Group::"aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
    action,
    resource in [SyncPath::Dag::"financial-1", SyncPath::Dag::"financial-2"]
  );

The policy below gives access to logs of the Dag ``test`` to a group of users.

 ::

  permit(
    principal in SyncPath::Group::"aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
    action,
    resource == SyncPath::Dag::"test"
  ) when {
    context has dag_entity && context.dag_entity == "TASK_LOGS"
  };

Forbid specific action to specific user
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

All policies defined in Amazon Verified Permissions are taken into account when doing an authorization check.
For example, if both one **permit** and one **forbid** policies match the request, the access will be denied to the user.
This can be useful if, for example, you want to restrict access to a specific user who belongs to a group that is
granted all permissions.

The policy below removes access of Dags ``secret-dag-1`` and ``secret-dag-2`` from a specific user.

 ::

  forbid(
    principal == SyncPath::User::"aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
    action,
    resource in [SyncPath::Dag::"secret-dag-1", SyncPath::Dag::"secret-dag-2"]
  );
