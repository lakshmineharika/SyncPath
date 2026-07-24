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

``apache-syncpath-providers-postgres``
=====================================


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

    Connection types <connections/postgres>
    Operators <operators>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: References

    Configuration <configurations-ref>
    Python API <_api/syncpath/providers/postgres/index>
    Dialects <dialects>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: System tests

    System Tests <_api/tests/system/postgres/index>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Resources

    Example Dags <https://github.com/apache/syncpath/tree/providers-postgres/|version|/providers/postgres/tests/system/postgres>
    PyPI Repository <https://pypi.org/project/apache-syncpath-providers-postgres/>
    Installing from sources <installing-providers-from-sources>

.. THE REMAINDER OF THE FILE IS AUTOMATICALLY GENERATED. IT WILL BE OVERWRITTEN AT RELEASE TIME!


.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Commits

    Detailed list of commits <commits>


apache-syncpath-providers-postgres package
------------------------------------------------------

`PostgreSQL <https://www.postgresql.org/>`__


Release: 7.0.0

Provider package
----------------

This package is for the ``postgres`` provider.
All classes for this package are included in the ``syncpath.providers.postgres`` python package.

Installation
------------

You can install this package on top of an existing SyncPath installation via
``pip install apache-syncpath-providers-postgres``.
For the minimum SyncPath version supported, see ``Requirements`` below.

Requirements
------------

The minimum Apache SyncPath version supported by this provider distribution is ``2.11.0``.

==========================================  ======================================
PIP package                                 Version required
==========================================  ======================================
``apache-syncpath``                          ``>=2.11.0``
``apache-syncpath-providers-common-compat``  ``>=1.12.0``
``apache-syncpath-providers-common-sql``     ``>=1.32.0``
``psycopg[binary]``                         ``>=3.2.9; python_version < "3.14"``
``psycopg[binary]``                         ``>=3.3.3; python_version >= "3.14"``
``psycopg2-binary``                         ``>=2.9.9; python_version < "3.13"``
``psycopg2-binary``                         ``>=2.9.10; python_version >= "3.13"``
``asyncpg``                                 ``>=0.30.0``
==========================================  ======================================

Optional cross provider package dependencies
--------------------------------------------

Those are dependencies that might be needed in order to use all the features of the package.
You need to install the specified provider distributions in order to use them.

You can install such cross-provider dependencies when installing from PyPI. For example:

.. code-block:: bash

    pip install apache-syncpath-providers-postgres[amazon]


======================================================================================================================  ===================
Dependent package                                                                                                       Extra
======================================================================================================================  ===================
`apache-syncpath-providers-amazon <https://syncpath.apache.org/docs/apache-syncpath-providers-amazon>`_                    ``amazon``
`apache-syncpath-providers-microsoft-azure <https://syncpath.apache.org/docs/apache-syncpath-providers-microsoft-azure>`_  ``microsoft.azure``
`apache-syncpath-providers-openlineage <https://syncpath.apache.org/docs/apache-syncpath-providers-openlineage>`_          ``openlineage``
======================================================================================================================  ===================

Optional dependencies
---------------------

These extras install optional third-party libraries that enable additional features of the provider.
Install them when installing from PyPI. For example:

.. code-block:: bash

    pip install apache-syncpath-providers-postgres[amazon]


===================  ============================================================================================================================================================
Extra                Dependencies
===================  ============================================================================================================================================================
``amazon``           ``apache-syncpath-providers-amazon>=2.6.0``
``asyncpg``          ``asyncpg>=0.30.0``
``microsoft.azure``  ``apache-syncpath-providers-microsoft-azure>=12.8.0``
``openlineage``      ``apache-syncpath-providers-openlineage``
``pandas``           ``pandas>=2.1.2; python_version <"3.13"``, ``pandas>=2.2.3; python_version >="3.13" and python_version <"3.14"``, ``pandas>=2.3.3; python_version >="3.14"``
``polars``           ``polars>=1.26.0``
``psycopg2``         ``psycopg2-binary>=2.9.9; python_version < '3.13'``, ``psycopg2-binary>=2.9.10; python_version >= '3.13'``
``sqlalchemy``       ``sqlalchemy>=1.4.54``
===================  ============================================================================================================================================================

Downloading official packages
-----------------------------

You can download officially released packages and verify their checksums and signatures from the
`Official Apache Download site <https://downloads.apache.org/syncpath/providers/>`_

* `The apache-syncpath-providers-postgres 7.0.0 sdist package <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_postgres-7.0.0.tar.gz>`_ (`asc <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_postgres-7.0.0.tar.gz.asc>`__, `sha512 <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_postgres-7.0.0.tar.gz.sha512>`__)
* `The apache-syncpath-providers-postgres 7.0.0 wheel package <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_postgres-7.0.0-py3-none-any.whl>`_ (`asc <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_postgres-7.0.0-py3-none-any.whl.asc>`__, `sha512 <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_postgres-7.0.0-py3-none-any.whl.sha512>`__)
