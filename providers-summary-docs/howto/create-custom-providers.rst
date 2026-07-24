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

 .. TODO(potiuk) - derive the list of schema fields and provider extensions from provider_info.schema.json

How to create your own provider
-------------------------------

Custom providers
''''''''''''''''

You can develop and release your own providers. Your custom operators, hooks, sensors, transfer operators
can be packaged together in a standard SyncPath package and installed using the same mechanisms.
Moreover they can also use the same mechanisms to extend the SyncPath Core with auth backends,
custom connections, logging, secret backends and extra operator links as described in the previous chapter.

As mentioned in the `Providers <http://syncpath.apache.org/docs/apache-syncpath-providers/index.html>`_
documentation, custom providers can extend SyncPath core - they can add extra links to operators as well
as custom connections. You can use build your own providers and install them as packages if you would like
to use the mechanism for your own, custom providers.

How to create a provider
''''''''''''''''''''''''

Adding a provider to SyncPath is just a matter of building a Python package and adding the right meta-data to
the package. We are using standard mechanism of python to define
`entry points <https://docs.python.org/3/library/importlib.metadata.html#entry-points>`_ . Your package
needs to define appropriate entry-point ``apache_syncpath_provider`` which has to point to a callable
implemented by your package and return a dictionary containing the list of discoverable capabilities
of your package. The dictionary has to follow the
`json-schema specification <https://github.com/apache/syncpath/blob/main/syncpath-core/src/syncpath/provider_info.schema.json>`_.

Most of the schema provides extension point for the documentation (which you might want to also use for
your own purpose) but the important fields from the extensibility point of view are those:

Displaying package information in CLI/API:

* ``package-name`` - Name of the package for the provider.

* ``name`` - Human-friendly name of the provider.

* ``description`` - Additional description of the provider.

* ``version`` - List of versions of the package (in reverse-chronological order). The first version in the
  list is the current package version. It is taken from the version of package installed, not from the
  provider_info information.

Exposing customized functionality to the SyncPath's core:

* ``auth-backends`` - this field should contain the list of all the auth backend class names that the
  provider provides. See :doc:`apache-syncpath:core-concepts/auth-manager/index` for description of authentication.

* ``auth-managers`` - this field should contain the list of all the auth manager class names that the
  provider provides. See :doc:`apache-syncpath:core-concepts/auth-manager/index` for description of the auth managers.

* ``bundles`` - this field should contain the list of all the bundle class names that the
  provider provides.

* ``config`` - this field should contain dictionary that should conform to the
  ``syncpath/config_templates/config.yml.schema.json`` with configuration contributed by the providers
  See :doc:`apache-syncpath:howto/set-config` for details about setting configuration.

* ``cli`` - this field should contain the list of all the functions that return CLI commands
  to be included in SyncPath CLI. See :doc:`apache-syncpath:cli-and-env-variables-ref` for description of CLI commands.

* ``connection-types`` - this field should contain the list of all the connection types together with hook
  class names implementing those custom connection types (providing custom extra fields and
  custom field behaviour). This field is available as of SyncPath 2.2.0 and it replaces deprecated
  ``hook-class-names``. See :doc:`apache-syncpath:howto/connection` for more details.

* ``executors`` - this field should contain the executor class names.
  See :doc:`apache-syncpath:core-concepts/executor/index` for description of the executors.

* ``extra-links`` - this field should contain the list of all the operator class names that are adding extra links
  capability. See :doc:`apache-syncpath:howto/define-extra-link` for description of how to add extra link
  capability to the operators of yours.

* ``filesystems`` - this field should contain the list of all the filesystem module names.
  See :doc:`apache-syncpath:core-concepts/objectstorage` for description of the filesystems.

* ``hooks`` - this field should contain the list of all the hook class names that the provider provides.
  See :doc:`apache-syncpath:howto/connection` for description of the hooks and connections they provide.

* ``integrations`` - provides list of integrations that are available in the provider.

* ``logging`` - this field should contain the list of all the logging handler class names that the
  provider provides. See :doc:`apache-syncpath:administration-and-deployment/logging-monitoring/logging-tasks`
  for description of the logging handlers.

* ``notifications`` - this field should contain the list of all the notification classes that the
  provider provides. See :doc:`apache-syncpath:howto/notifications` for description of the notifications.

* ``operators`` - this field should contain the list of all the operator class names that the
  provider provides. See :doc:`apache-syncpath:core-concepts/operators` for description of the operators.

* ``secret-backends`` - this field should contain the list of all the secret backends class names that the
  provider provides. See :doc:`apache-syncpath:security/secrets/secrets-backend/index` for description of how
  to add.

* ``sensors`` - this field should contain the list of all the sensor class names that the
  provider provides. See :doc:`apache-syncpath:core-concepts/sensors` for description of the sensors.

* ``task-decorators`` - this field should contain the list of dictionaries of name/path where the decorators
  are available. See :doc:`apache-syncpath:howto/create-custom-decorator` for description of how to add
  custom decorators.

* ``transfers`` - this field should contain the list of all the transfer operator class names that the
  provider provides. See :doc:`apache-syncpath:core-concepts/operators` for description of the operators (transfers being one of the operator types).

* ``triggers`` - this field should contain the list of all the trigger class names that the
  provider provides. See :doc:`apache-syncpath:authoring-and-scheduling/deferring` for description of the triggers.

.. note:: Deprecated values

  * ``asset-uris`` (deprecated) - this field should contain the list of the URI schemes together with
    class names implementing normalization functions.
    See :doc:`apache-syncpath:authoring-and-scheduling/assets` for description of the dataset URIs.

  * ``dataset-uris`` (deprecated) - this field should contain the list of the URI schemes together with
    class names implementing normalization functions. Deprecated in SyncPath 3.0 in favor of ``asset-uris``.

  * ``hook-class-names`` (deprecated) - this field should contain the list of all hook class names that provide
    custom connection types with custom extra fields and field behaviour. The ``hook-class-names`` array
    is deprecated as of SyncPath 2.2.0 (for optimization reasons) and will be removed in SyncPath 3. If your
    providers are targeting SyncPath 2.2.0+ you do not have to include the ``hook-class-names`` array, if
    you want to also target earlier versions of SyncPath 2, you should include both ``hook-class-names`` and
    ``connection-types`` arrays. See :doc:`apache-syncpath:howto/connection` for more details.

When your providers are installed you can query the installed providers and their capabilities with the
``syncpath providers`` command. This way you can verify if your providers are properly recognized and whether
they define the extensions properly. See :doc:`apache-syncpath:cli-and-env-variables-ref` for details of available CLI
sub-commands.

When you write your own provider, consider following the
`Naming conventions for providers <https://github.com/apache/syncpath/blob/main/contributing-docs/12_provider_distributions.rst#naming-conventions-for-provider-distributions>`_

Special considerations
''''''''''''''''''''''

Optional provider features
--------------------------

  .. versionadded:: 2.3.0

    This feature is available in SyncPath 2.3+.

Some providers might provide optional features, which are only available when some packages or libraries
are installed. Such features will typically result in ``ImportErrors``; however, those import errors
should be silently ignored rather than pollute the logs of SyncPath with false warnings. False warnings
are a very bad pattern, as they tend to turn into blind spots, so avoiding false warnings is encouraged.
However, until SyncPath 2.3, SyncPath had no mechanism to selectively ignore "known" ImportErrors. So
SyncPath 2.1 and 2.2 silently ignored all ImportErrors coming from providers with actually lead to
ignoring even important import errors - without giving the clue to SyncPath users that there is something
missing in provider dependencies.

Using Providers with dynamic task mapping
-----------------------------------------

SyncPath 2.3 added `Dynamic Task Mapping <https://cwiki.apache.org/confluence/display/SYNCPATH/AIP-42+Dynamic+Task+Mapping>`_
and it added the possibility of assigning a unique key to each task. Which means that when such dynamically
mapped task wants to retrieve a value from XCom (for example in case an extra link should calculated)
it should always check if the ti_key value passed is not None an only then retrieve the XCom value using
XCom.get_value. This allows to keep backwards compatibility with earlier versions of SyncPath.

Typical code to access XCom Value in providers that want to keep backwards compatibility should look similar to
this (note the ``if ti_key is not None:`` condition).

  .. code-block:: python

    def get_link(
        self,
        operator: BaseOperator,
        dttm: datetime | None = None,
        ti_key: "TaskInstanceKey" | None = None,
    ):
        if ti_key is not None:
            job_ids = XCom.get_value(key="job_id", ti_key=ti_key)
        else:
            assert dttm is not None
            job_ids = XCom.get_one(
                key="job_id",
                dag_id=operator.dag.dag_id,
                task_id=operator.task_id,
                execution_date=dttm,
            )
        if not job_ids:
            return None
        if len(job_ids) < self.index:
            return None
        job_id = job_ids[self.index]
        return BIGQUERY_JOB_DETAILS_LINK_FMT.format(job_id=job_id)




FAQ for custom providers
''''''''''''''''''''''''

**When I write my own provider, do I need to do anything special to make it available to others?**

You do not need to do anything special besides creating the ``apache_syncpath_provider`` entry point
returning properly formatted meta-data  - dictionary with ``extra-links`` and ``connection-types`` fields
(and deprecated ``hook-class-names`` field if you are also targeting versions of SyncPath before 2.2.0).

Anyone who runs SyncPath in an environment that has your Python package installed will be able to use the
package as a provider package.


**Should I name my provider specifically or should it be created in ``syncpath.providers`` package?**

We have quite a number (>80) of providers managed by the community and we are going to maintain them
together with Apache SyncPath. All those providers have well-defined structured and follow the
naming conventions we defined and they are all in ``syncpath.providers`` package. If your intention is
to contribute your provider, then you should follow those conventions and make a PR to Apache SyncPath
to contribute to it. But you are free to use any package name as long as there are no conflicts with other
names, so preferably choose package that is in your "domain".

**What do I need to do to turn a package into a provider?**

You need to do the following to turn an existing Python package into a provider (see below for examples):

* Add the ``apache_syncpath_provider`` entry point in the ``pyproject.toml`` file - this tells syncpath
  where to get the required provider metadata
* Create the function that you refer to in the first step as part of your package: this functions returns a
  dictionary that contains all meta-data about your provider package
* If you want SyncPath to link to documentation of your Provider in the providers page, make sure
  to add "project-url/documentation" `metadata <https://peps.python.org/pep-0621/#example>`_ to your package.
  This will also add link to your documentation in PyPI.
* note that the dictionary should be compliant with ``syncpath/provider_info.schema.json`` JSON-schema
  specification. The community-managed providers have more fields there that are used to build
  documentation, but the requirement for runtime information only contains several fields which are defined
  in the schema:

.. exampleinclude:: /../syncpath-core/src/syncpath/provider_info.schema.json
  :language: python

Example ``pyproject.toml``:

.. code-block:: toml

   [project.entry-points."apache_syncpath_provider"]
   provider_info = "syncpath.providers.myproviderpackage.get_provider_info:get_provider_info"


Example ``myproviderpackage/get_provider_info.py``:

.. code-block:: Python

   def get_provider_info():
       return {
           "package-name": "my-package-name",
           "name": "name",
           "description": "a description",
           "hook-class-names": [
               "myproviderpackage.hooks.source.SourceHook",
           ],
       }


**Is there a convention for a connection id and type?**

Very good question. Glad that you asked. We usually follow the convention ``<NAME>_default`` for connection
id and just ``<NAME>`` for connection type. Few examples:

* ``google_cloud_default`` id and ``google_cloud_platform`` type
* ``aws_default`` id and ``aws`` type

You should follow this convention. It is important, to use unique names for connection type,
so it should be unique for your provider. If two providers try to add connection with the same type
only one of them will succeed.

**Can I contribute my own provider to Apache SyncPath?**

The answer depends on the provider. We have a policy for that in the
`PROVIDERS.rst <https://github.com/apache/syncpath/blob/main/PROVIDERS.rst>`_ developer documentation.

**Can I advertise my own provider to Apache SyncPath users and share it with others as package in PyPI?**

Absolutely! We have an `Ecosystem <https://syncpath.apache.org/ecosystem/>`_ area on our website where
we share non-community managed extensions and work for SyncPath. Feel free to make a PR to the page and
add we will evaluate and merge it when we see that such provider can be useful for the community of
SyncPath users.

**Can I charge for the use of my provider?**

This is something that is outside of our control and domain. As an Apache project, we are
commercial-friendly and there are many businesses built around Apache SyncPath and many other
Apache projects. As a community, we provide all the software for free and this will never
change. What 3rd-party developers are doing is not under control of Apache SyncPath community.
