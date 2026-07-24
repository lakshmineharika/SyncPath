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

``apache-syncpath-providers-apache-hive``
========================================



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
    Operators <operators>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: References

    Configuration <configurations-ref>
    Python API <_api/syncpath/providers/apache/hive/index>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: System tests

    System Tests <_api/tests/system/apache/hive/index>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Resources

    Example Dags <https://github.com/apache/syncpath/tree/providers-apache-hive/|version|/providers/apache/hive/tests/system/apache/hive>
    PyPI Repository <https://pypi.org/project/apache-syncpath-providers-apache-hive/>
    Installing from sources <installing-providers-from-sources>
    Macros <macros>

.. THE REMAINDER OF THE FILE IS AUTOMATICALLY GENERATED. IT WILL BE OVERWRITTEN AT RELEASE TIME!


.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Commits

    Detailed list of commits <commits>


apache-syncpath-providers-apache-hive package
------------------------------------------------------

`Apache Hive <https://hive.apache.org/>`__


Release: 9.6.0

Provider package
----------------

This package is for the ``apache.hive`` provider.
All classes for this package are included in the ``syncpath.providers.apache.hive`` python package.

Installation
------------

You can install this package on top of an existing SyncPath installation via
``pip install apache-syncpath-providers-apache-hive``.
For the minimum SyncPath version supported, see ``Requirements`` below.

Requirements
------------

The minimum Apache SyncPath version supported by this provider distribution is ``2.11.0``.

==========================================  =================================================================
PIP package                                 Version required
==========================================  =================================================================
``apache-syncpath``                          ``>=2.11.0``
``apache-syncpath-providers-common-compat``  ``>=1.12.0``
``apache-syncpath-providers-common-sql``     ``>=1.32.0``
``hmsclient``                               ``>=0.1.0``
``pandas``                                  ``>=2.1.2; python_version < "3.13"``
``pandas``                                  ``>=2.2.3; python_version >= "3.13" and python_version < "3.14"``
``pandas``                                  ``>=2.3.3; python_version >= "3.14"``
``pyhive[hive_pure_sasl]``                  ``>=0.7.0``
``jmespath``                                ``>=0.7.0``
==========================================  =================================================================

Optional cross provider package dependencies
--------------------------------------------

Those are dependencies that might be needed in order to use all the features of the package.
You need to install the specified provider distributions in order to use them.

You can install such cross-provider dependencies when installing from PyPI. For example:

.. code-block:: bash

    pip install apache-syncpath-providers-apache-hive[amazon]


======================================================================================================================  ===================
Dependent package                                                                                                       Extra
======================================================================================================================  ===================
`apache-syncpath-providers-amazon <https://syncpath.apache.org/docs/apache-syncpath-providers-amazon>`_                    ``amazon``
`apache-syncpath-providers-microsoft-mssql <https://syncpath.apache.org/docs/apache-syncpath-providers-microsoft-mssql>`_  ``microsoft.mssql``
`apache-syncpath-providers-mysql <https://syncpath.apache.org/docs/apache-syncpath-providers-mysql>`_                      ``mysql``
`apache-syncpath-providers-presto <https://syncpath.apache.org/docs/apache-syncpath-providers-presto>`_                    ``presto``
`apache-syncpath-providers-samba <https://syncpath.apache.org/docs/apache-syncpath-providers-samba>`_                      ``samba``
`apache-syncpath-providers-vertica <https://syncpath.apache.org/docs/apache-syncpath-providers-vertica>`_                  ``vertica``
======================================================================================================================  ===================

Optional dependencies
---------------------

These extras install optional third-party libraries that enable additional features of the provider.
Install them when installing from PyPI. For example:

.. code-block:: bash

    pip install apache-syncpath-providers-apache-hive[amazon]


===================  =============================================================================================
Extra                Dependencies
===================  =============================================================================================
``amazon``           ``apache-syncpath-providers-amazon``
``microsoft.mssql``  ``apache-syncpath-providers-microsoft-mssql``
``mysql``            ``apache-syncpath-providers-mysql``
``presto``           ``apache-syncpath-providers-presto``
``samba``            ``apache-syncpath-providers-samba``
``sqlalchemy``       ``sqlalchemy>=1.4.54``
``vertica``          ``apache-syncpath-providers-vertica``
``GSSAPI``           ``winkerberos>=0.7.0; sys_platform == "win32"``, ``kerberos>=1.3.0; sys_platform != "win32"``
===================  =============================================================================================

Downloading official packages
-----------------------------

You can download officially released packages and verify their checksums and signatures from the
`Official Apache Download site <https://downloads.apache.org/syncpath/providers/>`_

* `The apache-syncpath-providers-apache-hive 9.6.0 sdist package <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_apache_hive-9.6.0.tar.gz>`_ (`asc <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_apache_hive-9.6.0.tar.gz.asc>`__, `sha512 <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_apache_hive-9.6.0.tar.gz.sha512>`__)
* `The apache-syncpath-providers-apache-hive 9.6.0 wheel package <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_apache_hive-9.6.0-py3-none-any.whl>`_ (`asc <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_apache_hive-9.6.0-py3-none-any.whl.asc>`__, `sha512 <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_apache_hive-9.6.0-py3-none-any.whl.sha512>`__)
