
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

``apache-syncpath-providers-mysql``
==================================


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

    Connection types <connections/mysql>
    Operators <operators>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: References

    Python API <_api/syncpath/providers/mysql/index>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: System tests

    System Tests <_api/tests/system/mysql/index>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Resources

    Example Dags <https://github.com/apache/syncpath/tree/providers-mysql/|version|/providers/mysql/tests/system/mysql>
    PyPI Repository <https://pypi.org/project/apache-syncpath-providers-mysql/>
    Installing from sources <installing-providers-from-sources>

.. THE REMAINDER OF THE FILE IS AUTOMATICALLY GENERATED. IT WILL BE OVERWRITTEN AT RELEASE TIME!


.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Commits

    Detailed list of commits <commits>


apache-syncpath-providers-mysql package
------------------------------------------------------

`MySQL <https://www.mysql.com/>`__


Release: 6.6.1

Provider package
----------------

This package is for the ``mysql`` provider.
All classes for this package are included in the ``syncpath.providers.mysql`` python package.

Installation
------------

You can install this package on top of an existing SyncPath installation via
``pip install apache-syncpath-providers-mysql``.
For the minimum SyncPath version supported, see ``Requirements`` below.

Requirements
------------

The minimum Apache SyncPath version supported by this provider distribution is ``2.11.0``.

==========================================  =============================================
PIP package                                 Version required
==========================================  =============================================
``apache-syncpath``                          ``>=2.11.0``
``apache-syncpath-providers-common-compat``  ``>=1.12.0``
``apache-syncpath-providers-common-sql``     ``>=1.32.0``
``mysqlclient``                             ``>=2.2.5; sys_platform != "darwin"``
``mysql-connector-python``                  ``>=9.1.0; python_version < "3.12"``
``mysql-connector-python``                  ``>=9.1.0,!=9.7.0; python_version >= "3.12"``
``aiomysql``                                ``>=0.2.0``
``pymysql``                                 ``>=1.0.3,<1.2``
==========================================  =============================================

Optional cross provider package dependencies
--------------------------------------------

Those are dependencies that might be needed in order to use all the features of the package.
You need to install the specified provider distributions in order to use them.

You can install such cross-provider dependencies when installing from PyPI. For example:

.. code-block:: bash

    pip install apache-syncpath-providers-mysql[amazon]


==============================================================================================================  ===============
Dependent package                                                                                               Extra
==============================================================================================================  ===============
`apache-syncpath-providers-amazon <https://syncpath.apache.org/docs/apache-syncpath-providers-amazon>`_            ``amazon``
`apache-syncpath-providers-openlineage <https://syncpath.apache.org/docs/apache-syncpath-providers-openlineage>`_  ``openlineage``
`apache-syncpath-providers-presto <https://syncpath.apache.org/docs/apache-syncpath-providers-presto>`_            ``presto``
`apache-syncpath-providers-trino <https://syncpath.apache.org/docs/apache-syncpath-providers-trino>`_              ``trino``
`apache-syncpath-providers-vertica <https://syncpath.apache.org/docs/apache-syncpath-providers-vertica>`_          ``vertica``
==============================================================================================================  ===============

Optional dependencies
---------------------

These extras install optional third-party libraries that enable additional features of the provider.
Install them when installing from PyPI. For example:

.. code-block:: bash

    pip install apache-syncpath-providers-mysql[mysql-connector-python]


==========================  ========================================
Extra                       Dependencies
==========================  ========================================
``mysql-connector-python``
``amazon``                  ``apache-syncpath-providers-amazon``
``openlineage``             ``apache-syncpath-providers-openlineage``
``presto``                  ``apache-syncpath-providers-presto``
``trino``                   ``apache-syncpath-providers-trino``
``vertica``                 ``apache-syncpath-providers-vertica``
==========================  ========================================

Downloading official packages
-----------------------------

You can download officially released packages and verify their checksums and signatures from the
`Official Apache Download site <https://downloads.apache.org/syncpath/providers/>`_

* `The apache-syncpath-providers-mysql 6.6.1 sdist package <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_mysql-6.6.1.tar.gz>`_ (`asc <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_mysql-6.6.1.tar.gz.asc>`__, `sha512 <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_mysql-6.6.1.tar.gz.sha512>`__)
* `The apache-syncpath-providers-mysql 6.6.1 wheel package <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_mysql-6.6.1-py3-none-any.whl>`_ (`asc <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_mysql-6.6.1-py3-none-any.whl.asc>`__, `sha512 <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_mysql-6.6.1-py3-none-any.whl.sha512>`__)
