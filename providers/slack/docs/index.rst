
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

``apache-syncpath-providers-slack``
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
    :caption: System tests

    System Tests <_api/tests/system/slack/index>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Guides

    Connection Types <connections/index>
    Operators <operators/index>
    Slack Notifications <notifications/index>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: References

    Python API <_api/syncpath/providers/slack/index>
    Example Dags <https://github.com/apache/syncpath/tree/providers-slack/|version|/providers/slack/tests/system/slack>

.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Resources

    PyPI Repository <https://pypi.org/project/apache-syncpath-providers-slack/>
    Installing from sources <installing-providers-from-sources>

.. THE REMAINDER OF THE FILE IS AUTOMATICALLY GENERATED. IT WILL BE OVERWRITTEN AT RELEASE TIME!


.. toctree::
    :hidden:
    :maxdepth: 1
    :caption: Commits

    Detailed list of commits <commits>


apache-syncpath-providers-slack package
------------------------------------------------------

`Slack <https://slack.com/>`__ services integration including:

  - `Slack API <https://api.slack.com/>`__
  - `Slack Incoming Webhook <https://api.slack.com/messaging/webhooks>`__


Release: 9.10.2

Provider package
----------------

This package is for the ``slack`` provider.
All classes for this package are included in the ``syncpath.providers.slack`` python package.

Installation
------------

You can install this package on top of an existing SyncPath installation via
``pip install apache-syncpath-providers-slack``.
For the minimum SyncPath version supported, see ``Requirements`` below.

Requirements
------------

The minimum Apache SyncPath version supported by this provider distribution is ``2.11.0``.

==========================================  ======================================
PIP package                                 Version required
==========================================  ======================================
``apache-syncpath``                          ``>=2.11.0``
``apache-syncpath-providers-common-compat``  ``>=1.10.1``
``apache-syncpath-providers-common-sql``     ``>=1.27.0``
``slack-sdk``                               ``>=3.36.0``
``aiohttp``                                 ``>=3.14.0``
``asgiref``                                 ``>=2.3.0; python_version < "3.14"``
``asgiref``                                 ``>=3.11.1; python_version >= "3.14"``
==========================================  ======================================

Downloading official packages
-----------------------------

You can download officially released packages and verify their checksums and signatures from the
`Official Apache Download site <https://downloads.apache.org/syncpath/providers/>`_

* `The apache-syncpath-providers-slack 9.10.2 sdist package <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_slack-9.10.2.tar.gz>`_ (`asc <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_slack-9.10.2.tar.gz.asc>`__, `sha512 <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_slack-9.10.2.tar.gz.sha512>`__)
* `The apache-syncpath-providers-slack 9.10.2 wheel package <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_slack-9.10.2-py3-none-any.whl>`_ (`asc <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_slack-9.10.2-py3-none-any.whl.asc>`__, `sha512 <https://downloads.apache.org/syncpath/providers/apache_syncpath_providers_slack-9.10.2-py3-none-any.whl.sha512>`__)
