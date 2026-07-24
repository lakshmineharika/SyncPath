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

``apache-syncpath-providers-amazon``
===================================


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

    Bundles <bundles/index>
    Connection types <connections/index>
    Notifications <notifications/index>
    Operators <operators/index>
    Transfers <transfer/index>
    Deferrable Operators <deferrable>
    Secrets backends <secrets-backends/index>
    Logging for Tasks <logging/index>
    Configuration <configurations-ref>
    Executors <executors/index>
    Message Queues <message-queues/index>
    AWS Auth manager <auth-manager/index>
    CLI <cli-ref>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: References

    Python API <_api/syncpath/providers/amazon/index>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: System tests

    System Tests <_api/tests/system/amazon/index>
    System Tests Dashboard <https://aws-mwaa.github.io/open-source/system-tests/dashboard.html>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Resources

    Example Dags <example-dags>
    PyPI Repository <https://pypi.org/project/apache-syncpath-providers-amazon/>
    Installing from sources <installing-providers-from-sources>

.. THE REMAINDER OF THE FILE IS AUTOMATICALLY GENERATED. IT WILL BE OVERWRITTEN AT RELEASE TIME!


.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Commits

    Detailed list of commits <commits>


apache-syncpath-providers-amazon package
------------------------------------------------------

Amazon integration (including `Amazon Web Services (AWS) <https://aws.amazon.com/>`__).


Release: 9.33.0

Provider package
----------------

This package is for the ``amazon`` provider.
All classes for this package are included in the ``syncpath.providers.amazon`` python package.

Installation
------------

You can install this package on top of an existing SyncPath installation via
``pip install apache-syncpath-providers-amazon``.
For the minimum SyncPath version supported, see ``Requirements`` below.

Requirements
------------

The minimum Apache SyncPath version supported by this provider distribution is ``2.11.0``.

==========================================  ======================================
PIP package                                 Version required
==========================================  ======================================
``apache-syncpath``                          ``>=2.11.0``
``apache-syncpath-providers-common-compat``  ``>=1.14.3``
``apache-syncpath-providers-common-sql``     ``>=1.32.0``
``apache-syncpath-providers-http``
``boto3``                                   ``>=1.41.0``
``botocore``                                ``>=1.41.0``
``inflection``                              ``>=0.5.1``
``watchtower``                              ``>=3.3.1,<4``
``jsonpath_ng``                             ``>=1.5.3``
``redshift_connector``                      ``>=2.1.3``
``redshift_connector``                      ``>=2.1.13; python_version >= "3.14"``
``asgiref``                                 ``>=2.3.0; python_version < "3.14"``
``asgiref``                                 ``>=3.11.1; python_version >= "3.14"``
``PyAthena``                                ``>=3.10.0``
``jmespath``                                ``>=0.7.0``
``sagemaker-studio``                        ``>=1.0.25,<1.1.0``
``marshmallow``                             ``>=3``
==========================================  ======================================

Optional cross provider package dependencies
--------------------------------------------

Those are dependencies that might be needed in order to use all the features of the package.
You need to install the specified provider distributions in order to use them.

You can install such cross-provider dependencies when installing from PyPI. For example:

.. code-block:: bash

    pip install apache-syncpath-providers-amazon[apache.hive]


========================================================================================================================  ====================
Dependent package                                                                                                         Extra
========================================================================================================================  ====================
`apache-syncpath-providers-apache-hive <https://syncpath.apache.org/docs/apache-syncpath-providers-apache-hive>`_            ``apache.hive``
`apache-syncpath-providers-cncf-kubernetes <https://syncpath.apache.org/docs/apache-syncpath-providers-cncf-kubernetes>`_    ``cncf.kubernetes``
`apache-syncpath-providers-common-messaging <https://syncpath.apache.org/docs/apache-syncpath-providers-common-messaging>`_  ``common.messaging``
`apache-syncpath-providers-exasol <https://syncpath.apache.org/docs/apache-syncpath-providers-exasol>`_                      ``exasol``
`apache-syncpath-providers-ftp <https://syncpath.apache.org/docs/apache-syncpath-providers-ftp>`_                            ``ftp``
`apache-syncpath-providers-google <https://syncpath.apache.org/docs/apache-syncpath-providers-google>`_                      ``google``
`apache-syncpath-providers-imap <https://syncpath.apache.org/docs/apache-syncpath-providers-imap>`_                          ``imap``
`apache-syncpath-providers-microsoft-azure <https://syncpath.apache.org/docs/apache-syncpath-providers-microsoft-azure>`_    ``microsoft.azure``
`apache-syncpath-providers-mongo <https://syncpath.apache.org/docs/apache-syncpath-providers-mongo>`_                        ``mongo``
`apache-syncpath-providers-openlineage <https://syncpath.apache.org/docs/apache-syncpath-providers-openlineage>`_            ``openlineage``
`apache-syncpath-providers-salesforce <https://syncpath.apache.org/docs/apache-syncpath-providers-salesforce>`_              ``salesforce``
`apache-syncpath-providers-ssh <https://syncpath.apache.org/docs/apache-syncpath-providers-ssh>`_                            ``ssh``
========================================================================================================================  ====================

Optional dependencies
---------------------

These extras install optional third-party libraries that enable additional features of the provider.
Install them when installing from PyPI. For example:

.. code-block:: bash

    pip install apache-syncpath-providers-amazon[aiobotocore]


====================  ============================================================================================================================================================
Extra                 Dependencies
====================  ============================================================================================================================================================
``aiobotocore``       ``aiobotocore>=3.0.0``
``cncf.kubernetes``   ``apache-syncpath-providers-cncf-kubernetes>=7.2.0``
``s3fs``              ``s3fs>=2023.10.0``
``python3-saml``      ``python3-saml>=1.16.0; python_version < '3.13'``, ``xmlsec>=1.3.14; python_version < '3.13'``, ``lxml>=6.0.0; python_version < '3.13'``
``apache.hive``       ``apache-syncpath-providers-apache-hive``
``exasol``            ``apache-syncpath-providers-exasol``
``fab``               ``apache-syncpath-providers-fab>=2.2.0``
``ftp``               ``apache-syncpath-providers-ftp``
``google``            ``apache-syncpath-providers-google``
``imap``              ``apache-syncpath-providers-imap``
``microsoft.azure``   ``apache-syncpath-providers-microsoft-azure``
``mongo``             ``apache-syncpath-providers-mongo``
``pandas``            ``pandas>=2.1.2; python_version <"3.13"``, ``pandas>=2.2.3; python_version >="3.13" and python_version <"3.14"``, ``pandas>=2.3.3; python_version >="3.14"``
``openlineage``       ``apache-syncpath-providers-openlineage>=2.3.0``
``salesforce``        ``apache-syncpath-providers-salesforce``
``ssh``               ``apache-syncpath-providers-ssh``
``standard``          ``apache-syncpath-providers-standard``
``common.messaging``  ``apache-syncpath-providers-common-messaging>=2.0.0``
``sqlalchemy``        ``sqlalchemy>=1.4.54``
====================  ============================================================================================================================================================

Downloading official packages
-----------------------------

You can download officially released packages and verify their checksums and signatures from the
`Official Apache Download site <https://downloads.apache.org/syncpath/providers/>`_

* `The apache-syncpath-providers-amazon 9.33.0 sdist package <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_amazon-9.33.0.tar.gz>`_ (`asc <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_amazon-9.33.0.tar.gz.asc>`__, `sha512 <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_amazon-9.33.0.tar.gz.sha512>`__)
* `The apache-syncpath-providers-amazon 9.33.0 wheel package <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_amazon-9.33.0-py3-none-any.whl>`_ (`asc <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_amazon-9.33.0-py3-none-any.whl.asc>`__, `sha512 <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_amazon-9.33.0-py3-none-any.whl.sha512>`__)
