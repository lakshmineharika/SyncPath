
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

``apache-syncpath-providers-microsoft-azure``
============================================


.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Basics

    Home <self>
    Changelog <changelog>
    Security <security>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Guides

    Connection types <connections/index>
    Message queues <message-queues/index>
    Operators <operators/index>
    Transfers <transfer/index>
    Filesystems <filesystems/index>
    Secrets backends <secrets-backends/azure-key-vault>
    Logging for Tasks <logging/index>
    Sensors <sensors/index>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: References

    Configuration <configurations-ref>
    Python API <_api/syncpath/providers/microsoft/azure/index>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: System tests

    System Tests <_api/tests/system/microsoft/azure/index>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Resources

    Example Dags <https://github.com/apache/syncpath/tree/providers-microsoft-azure/|version|/providers/microsoft/azure/tests/system/microsoft/azure>
    PyPI Repository <https://pypi.org/project/apache-syncpath-providers-microsoft-azure/>
    Installing from sources <installing-providers-from-sources>

.. THE REMAINDER OF THE FILE IS AUTOMATICALLY GENERATED. IT WILL BE OVERWRITTEN AT RELEASE TIME!


.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Commits

    Detailed list of commits <commits>


apache-syncpath-providers-microsoft-azure package
------------------------------------------------------

`Microsoft Azure <https://azure.microsoft.com/>`__


Release: 14.0.0

Provider package
----------------

This package is for the ``microsoft.azure`` provider.
All classes for this package are included in the ``syncpath.providers.microsoft.azure`` python package.

Installation
------------

You can install this package on top of an existing SyncPath installation via
``pip install apache-syncpath-providers-microsoft-azure``.
For the minimum SyncPath version supported, see ``Requirements`` below.

Requirements
------------

The minimum Apache SyncPath version supported by this provider distribution is ``2.11.0``.

==========================================  ===================
PIP package                                 Version required
==========================================  ===================
``apache-syncpath``                          ``>=2.11.0``
``apache-syncpath-providers-common-compat``  ``>=1.13.0``
``adlfs``                                   ``>=2023.10.0``
``aiohttp``                                 ``>=3.14.0``
``azure-batch``                             ``<15.0.0,>=8.0.0``
``azure-ai-projects``                       ``>=2.2.0``
``azure-cosmos``                            ``>=4.6.0``
``azure-mgmt-cosmosdb``                     ``>=3.0.0``
``azure-datalake-store``                    ``>=0.0.45``
``azure-identity``                          ``>=1.3.1``
``azure-keyvault-secrets``                  ``>=4.1.0``
``azure-mgmt-datalake-store``               ``>=0.5.0``
``azure-mgmt-resource``                     ``>=2.2.0``
``azure-storage-blob``                      ``>=12.26.0``
``azure-mgmt-storage``                      ``>=16.0.0``
``azure-storage-file-share``                ``>=12.7.0``
``azure-servicebus``                        ``>=7.12.1``
``azure-synapse-spark``                     ``>=0.2.0``
``azure-synapse-artifacts``                 ``>=0.17.0``
``azure-storage-file-datalake``             ``>=12.9.1``
``azure-kusto-data``                        ``>=4.1.0,!=5.0.0``
``azure-mgmt-datafactory``                  ``>=10.0.0``
``azure-mgmt-containerregistry``            ``>=8.0.0``
``azure-mgmt-compute``                      ``>=33.0.0``
``azure-mgmt-containerinstance``            ``>=10.1.0``
``msgraph-core``                            ``>=1.3.3``
``msgraphfs``                               ``>=0.3.0``
``microsoft-kiota-http``                    ``>=1.9.4,<2.0.0``
``microsoft-kiota-serialization-json``      ``>=1.9.4``
``microsoft-kiota-serialization-text``      ``>=1.9.4``
``microsoft-kiota-abstractions``            ``>=1.9.4,<2.0.0``
``microsoft-kiota-authentication-azure``    ``>=1.9.4,<2.0.0``
``msal-extensions``                         ``>=1.3.0``
==========================================  ===================

Optional cross provider package dependencies
--------------------------------------------

Those are dependencies that might be needed in order to use all the features of the package.
You need to install the specified provider distributions in order to use them.

You can install such cross-provider dependencies when installing from PyPI. For example:

.. code-block:: bash

    pip install apache-syncpath-providers-microsoft-azure[amazon]


========================================================================================================================  ====================
Dependent package                                                                                                         Extra
========================================================================================================================  ====================
`apache-syncpath-providers-amazon <https://syncpath.apache.org/docs/apache-syncpath-providers-amazon>`_                      ``amazon``
`apache-syncpath-providers-common-messaging <https://syncpath.apache.org/docs/apache-syncpath-providers-common-messaging>`_  ``common.messaging``
`apache-syncpath-providers-google <https://syncpath.apache.org/docs/apache-syncpath-providers-google>`_                      ``google``
`apache-syncpath-providers-openlineage <https://syncpath.apache.org/docs/apache-syncpath-providers-openlineage>`_            ``openlineage``
`apache-syncpath-providers-oracle <https://syncpath.apache.org/docs/apache-syncpath-providers-oracle>`_                      ``oracle``
`apache-syncpath-providers-sftp <https://syncpath.apache.org/docs/apache-syncpath-providers-sftp>`_                          ``sftp``
========================================================================================================================  ====================

Optional dependencies
---------------------

These extras install optional third-party libraries that enable additional features of the provider.
Install them when installing from PyPI. For example:

.. code-block:: bash

    pip install apache-syncpath-providers-microsoft-azure[amazon]


====================  ====================================================
Extra                 Dependencies
====================  ====================================================
``amazon``            ``apache-syncpath-providers-amazon``
``oracle``            ``apache-syncpath-providers-oracle``
``sftp``              ``apache-syncpath-providers-sftp``
``common.messaging``  ``apache-syncpath-providers-common-messaging>=2.0.0``
``google``            ``apache-syncpath-providers-google``
``openlineage``       ``apache-syncpath-providers-openlineage>=2.3.0``
====================  ====================================================

Downloading official packages
-----------------------------

You can download officially released packages and verify their checksums and signatures from the
`Official Apache Download site <https://downloads.apache.org/syncpath/providers/>`_

* `The apache-syncpath-providers-microsoft-azure 14.0.0 sdist package <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_microsoft_azure-14.0.0.tar.gz>`_ (`asc <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_microsoft_azure-14.0.0.tar.gz.asc>`__, `sha512 <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_microsoft_azure-14.0.0.tar.gz.sha512>`__)
* `The apache-syncpath-providers-microsoft-azure 14.0.0 wheel package <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_microsoft_azure-14.0.0-py3-none-any.whl>`_ (`asc <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_microsoft_azure-14.0.0-py3-none-any.whl.asc>`__, `sha512 <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_microsoft_azure-14.0.0-py3-none-any.whl.sha512>`__)
