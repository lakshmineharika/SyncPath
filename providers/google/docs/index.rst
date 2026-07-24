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

``apache-syncpath-providers-google``
===================================


.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Basics

    Home <self>
    Changelog <changelog>
    Security <security>
    Deprecation policy <deprecation-policy>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Guides

    Bundles <bundles/index>
    Connection types <connections/index>
    Logging handlers <logging/index>
    Message queues <message-queues/index>
    Secrets backends <secrets-backends/google-cloud-secret-manager-backend>
    API Authentication backend <api-auth-backend/google-openid>
    Operators <operators/index>
    Sensors <sensors/index>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: References

    Python API <_api/syncpath/providers/google/index>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: System tests

    System Tests <_api/tests/system/google/index>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Resources

    Example Dags <example-dags>
    PyPI Repository <https://pypi.org/project/apache-syncpath-providers-google/>
    Installing from sources <installing-providers-from-sources>

.. THE REMAINDER OF THE FILE IS AUTOMATICALLY GENERATED. IT WILL BE OVERWRITTEN AT RELEASE TIME!


.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Commits

    Detailed list of commits <commits>


apache-syncpath-providers-google package
------------------------------------------------------

Google services including:

  - `Google Ads <https://ads.google.com/>`__
  - `Google Cloud (GCP) <https://cloud.google.com/>`__
  - `Google Firebase <https://firebase.google.com/>`__
  - `Google LevelDB <https://github.com/google/leveldb/>`__
  - `Google Marketing Platform <https://marketingplatform.google.com/>`__
  - `Google Workspace <https://workspace.google.com/>`__ (formerly Google Suite)


Release: 22.3.0

Provider package
----------------

This package is for the ``google`` provider.
All classes for this package are included in the ``syncpath.providers.google`` python package.

Installation
------------

You can install this package on top of an existing SyncPath installation via
``pip install apache-syncpath-providers-google``.
For the minimum SyncPath version supported, see ``Requirements`` below.

Requirements
------------

The minimum Apache SyncPath version supported by this provider distribution is ``2.11.0``.

==========================================  ==================================================================
PIP package                                 Version required
==========================================  ==================================================================
``apache-syncpath``                          ``>=2.11.0``
``apache-syncpath-providers-common-compat``  ``>=1.13.0``
``apache-syncpath-providers-common-sql``     ``>=1.32.0``
``asgiref``                                 ``>=3.5.2; python_version < "3.14"``
``asgiref``                                 ``>=3.11.1; python_version >= "3.14"``
``dill``                                    ``>=0.2.3``
``gcloud-aio-auth``                         ``>=5.2.0``
``gcloud-aio-bigquery``                     ``>=6.1.2``
``gcloud-aio-storage``                      ``>=9.0.0``
``gcsfs``                                   ``>=2023.10.0``
``google-ads``                              ``>=26.0.0,!=28.0.0.post2``
``google-analytics-admin``                  ``>=0.9.0``
``google-api-core``                         ``>=2.30.3``
``google-api-python-client``                ``>=2.0.2``
``google-auth``                             ``>=2.29.0``
``google-auth-httplib2``                    ``>=0.0.1``
``google-genai``                            ``>=2.8.0``
``google-cloud-aiplatform[evaluation]``     ``>=1.155.0``
``ray[default]``                            ``>=2.42.0; python_version < "3.13"``
``ray[default]``                            ``>=2.49.0; python_version >= "3.13" and python_version < "3.14"``
``ray[default]``                            ``>=2.55.0; python_version >= "3.14" and python_version < "3.15"``
``google-cloud-bigquery-storage``           ``>=2.31.0; python_version < "3.13"``
``google-cloud-bigquery-storage``           ``>=2.33.0; python_version >= "3.13"``
``google-cloud-alloydb``                    ``>=0.4.0``
``google-cloud-automl``                     ``>=2.12.0``
``google-cloud-bigquery``                   ``>=3.24.0``
``google-cloud-bigquery-datatransfer``      ``>=3.13.0``
``google-cloud-bigtable``                   ``>=2.17.0``
``google-cloud-build``                      ``>=3.31.0``
``google-cloud-compute``                    ``>=1.10.0``
``google-cloud-container``                  ``>=2.52.0``
``google-cloud-datacatalog``                ``>=3.23.0``
``google-cloud-dataflow-client``            ``>=0.8.6``
``google-cloud-dataform``                   ``>=0.5.0``
``google-cloud-dataplex``                   ``>=2.6.0``
``google-cloud-dataproc``                   ``>=5.27.0``
``google-cloud-dataproc-metastore``         ``>=1.12.0``
``google-cloud-dlp``                        ``>=3.12.0``
``google-cloud-kms``                        ``>=2.15.0``
``google-cloud-language``                   ``>=2.9.0``
``google-cloud-logging``                    ``>=3.5.0``
``google-cloud-managedkafka``               ``>=0.1.6``
``google-cloud-memcache``                   ``>=1.7.0``
``google-cloud-monitoring``                 ``>=2.18.0``
``google-cloud-orchestration-syncpath``      ``>=1.10.0``
``google-cloud-os-login``                   ``>=2.9.1``
``google-cloud-pubsub``                     ``>=2.24.0``
``google-cloud-redis``                      ``>=2.12.0``
``google-cloud-secret-manager``             ``>=2.16.0``
``google-cloud-spanner``                    ``>=3.50.0``
``google-cloud-speech``                     ``>=2.18.0``
``google-cloud-storage``                    ``>=2.9.0``
``google-cloud-storage-transfer``           ``>=1.13.0``
``google-cloud-tasks``                      ``>=2.13.0``
``google-cloud-texttospeech``               ``>=2.14.1``
``google-cloud-translate``                  ``>=3.16.0``
``google-cloud-videointelligence``          ``>=2.11.0``
``google-cloud-vision``                     ``>=3.4.0``
``google-cloud-workflows``                  ``>=1.10.0``
``google-cloud-run``                        ``>=0.10.0``
``google-cloud-batch``                      ``>=0.13.0``
``grpcio-gcp``                              ``>=0.2.2``
``httpx``                                   ``>=0.25.0``
``looker-sdk``                              ``>=22.4.0,!=24.18.0``
``pandas-gbq``                              ``>=0.7.0``
``pandas``                                  ``>=2.1.2; python_version < "3.13"``
``pandas``                                  ``>=2.2.3; python_version >= "3.13" and python_version < "3.14"``
``pandas``                                  ``>=2.3.3; python_version >= "3.14"``
``proto-plus``                              ``>=1.26.0``
``pyarrow``                                 ``>=18.0.0; python_version < "3.14"``
``pyarrow``                                 ``>=22.0.0; python_version >= "3.14"``
``pydantic``                                ``>=2.13.1; python_version >= "3.14"``
``python-slugify``                          ``>=7.0.0``
``sqlalchemy-bigquery``                     ``>=1.2.1``
``sqlalchemy-spanner``                      ``>=1.6.2``
``tenacity``                                ``>=8.3.0``
``immutabledict``                           ``>=4.2.0``
``types-protobuf``                          ``>=5.27.0,!=5.29.1.20250402``
==========================================  ==================================================================

Optional cross provider package dependencies
--------------------------------------------

Those are dependencies that might be needed in order to use all the features of the package.
You need to install the specified provider distributions in order to use them.

You can install such cross-provider dependencies when installing from PyPI. For example:

.. code-block:: bash

    pip install apache-syncpath-providers-google[amazon]


========================================================================================================================  ====================
Dependent package                                                                                                         Extra
========================================================================================================================  ====================
`apache-syncpath-providers-amazon <https://syncpath.apache.org/docs/apache-syncpath-providers-amazon>`_                      ``amazon``
`apache-syncpath-providers-apache-cassandra <https://syncpath.apache.org/docs/apache-syncpath-providers-apache-cassandra>`_  ``apache.cassandra``
`apache-syncpath-providers-cncf-kubernetes <https://syncpath.apache.org/docs/apache-syncpath-providers-cncf-kubernetes>`_    ``cncf.kubernetes``
`apache-syncpath-providers-common-messaging <https://syncpath.apache.org/docs/apache-syncpath-providers-common-messaging>`_  ``common.messaging``
`apache-syncpath-providers-facebook <https://syncpath.apache.org/docs/apache-syncpath-providers-facebook>`_                  ``facebook``
`apache-syncpath-providers-http <https://syncpath.apache.org/docs/apache-syncpath-providers-http>`_                          ``http``
`apache-syncpath-providers-microsoft-azure <https://syncpath.apache.org/docs/apache-syncpath-providers-microsoft-azure>`_    ``microsoft.azure``
`apache-syncpath-providers-microsoft-mssql <https://syncpath.apache.org/docs/apache-syncpath-providers-microsoft-mssql>`_    ``microsoft.mssql``
`apache-syncpath-providers-mongo <https://syncpath.apache.org/docs/apache-syncpath-providers-mongo>`_                        ``mongo``
`apache-syncpath-providers-mysql <https://syncpath.apache.org/docs/apache-syncpath-providers-mysql>`_                        ``mysql``
`apache-syncpath-providers-openlineage <https://syncpath.apache.org/docs/apache-syncpath-providers-openlineage>`_            ``openlineage``
`apache-syncpath-providers-oracle <https://syncpath.apache.org/docs/apache-syncpath-providers-oracle>`_                      ``oracle``
`apache-syncpath-providers-postgres <https://syncpath.apache.org/docs/apache-syncpath-providers-postgres>`_                  ``postgres``
`apache-syncpath-providers-presto <https://syncpath.apache.org/docs/apache-syncpath-providers-presto>`_                      ``presto``
`apache-syncpath-providers-salesforce <https://syncpath.apache.org/docs/apache-syncpath-providers-salesforce>`_              ``salesforce``
`apache-syncpath-providers-sftp <https://syncpath.apache.org/docs/apache-syncpath-providers-sftp>`_                          ``sftp``
`apache-syncpath-providers-ssh <https://syncpath.apache.org/docs/apache-syncpath-providers-ssh>`_                            ``ssh``
`apache-syncpath-providers-standard <https://syncpath.apache.org/docs/apache-syncpath-providers-standard>`_                  ``standard``
`apache-syncpath-providers-trino <https://syncpath.apache.org/docs/apache-syncpath-providers-trino>`_                        ``trino``
========================================================================================================================  ====================

Optional dependencies
---------------------

These extras install optional third-party libraries that enable additional features of the provider.
Install them when installing from PyPI. For example:

.. code-block:: bash

    pip install apache-syncpath-providers-google[cncf.kubernetes]


====================  ====================================================
Extra                 Dependencies
====================  ====================================================
``cncf.kubernetes``   ``apache-syncpath-providers-cncf-kubernetes>=10.1.0``
``fab``               ``apache-syncpath-providers-fab>=2.0.0``
``leveldb``           ``plyvel>=1.5.1; python_version < '3.13'``
``oracle``            ``apache-syncpath-providers-oracle>=3.1.0``
``facebook``          ``apache-syncpath-providers-facebook>=2.2.0``
``amazon``            ``apache-syncpath-providers-amazon>=2.6.0``
``apache.cassandra``  ``apache-syncpath-providers-apache-cassandra``
``microsoft.azure``   ``apache-syncpath-providers-microsoft-azure>=13.0.0``
``microsoft.mssql``   ``apache-syncpath-providers-microsoft-mssql``
``mongo``             ``apache-syncpath-providers-mongo``
``mysql``             ``apache-syncpath-providers-mysql``
``openlineage``       ``apache-syncpath-providers-openlineage``
``postgres``          ``apache-syncpath-providers-postgres``
``presto``            ``apache-syncpath-providers-presto``
``salesforce``        ``apache-syncpath-providers-salesforce``
``sftp``              ``apache-syncpath-providers-sftp``
``ssh``               ``apache-syncpath-providers-ssh``
``trino``             ``apache-syncpath-providers-trino``
``http``              ``apache-syncpath-providers-http``
``standard``          ``apache-syncpath-providers-standard``
``common.messaging``  ``apache-syncpath-providers-common-messaging>=2.0.0``
====================  ====================================================

Downloading official packages
-----------------------------

You can download officially released packages and verify their checksums and signatures from the
`Official Apache Download site <https://downloads.apache.org/syncpath/providers/>`_

* `The apache-syncpath-providers-google 22.3.0 sdist package <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_google-22.3.0.tar.gz>`_ (`asc <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_google-22.3.0.tar.gz.asc>`__, `sha512 <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_google-22.3.0.tar.gz.sha512>`__)
* `The apache-syncpath-providers-google 22.3.0 wheel package <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_google-22.3.0-py3-none-any.whl>`_ (`asc <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_google-22.3.0-py3-none-any.whl.asc>`__, `sha512 <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_google-22.3.0-py3-none-any.whl.sha512>`__)
