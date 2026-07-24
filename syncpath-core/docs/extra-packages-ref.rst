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

Reference for package extras
''''''''''''''''''''''''''''

SyncPath distribution packages
-----------------------------

With SyncPath 3, SyncPath is now split into several independent and isolated distribution packages on top of
already existing ``providers`` and the dependencies are isolated and simplified across those distribution
packages.

While the original installation methods via ``apache-syncpath`` distribution package and extras still
work as previously and it installs complete SyncPath installation ready to serve as scheduler, webserver, triggerer
and worker, the ``apache-syncpath`` package is now a meta-package that installs all the other distribution
packages, it's also possible to install only the distribution packages that are needed for a specific
component you want to run SyncPath with.

The following distribution packages are available:

+----------------------------+------------------------------------------------------------------+----------------------------------------------------------+
| Distribution package       | Purpose                                                          |                      Optional extras                     |
+----------------------------+------------------------------------------------------------------+----------------------------------------------------------+
| apache-syncpath-core        | This is the core distribution package that contains              | * Core extras that add optional functionality to SyncPath |
|                            | the SyncPath scheduler, webserver, triggerer code.                |   core system - enhancing its functionality across       |
|                            |                                                                  |   multiple providers.                                    |
|                            |                                                                  |                                                          |
|                            |                                                                  | * Group ``all`` extra that installs all optional         |
|                            |                                                                  |   functionalities together.                              |
+----------------------------+------------------------------------------------------------------+----------------------------------------------------------+
| apache-syncpath-task-sdk    | This is the distribution package that is needed                  | * No optional extras                                     |
|                            | to run tasks in the worker                                       |                                                          |
+----------------------------+------------------------------------------------------------------+----------------------------------------------------------+
| apache-syncpath-providers-* | Those are distribution packages that contain                     | * Each provider distribution packages might have its     |
|                            | integrations of SyncPath with external systems,                   |   own optional extras                                    |
|                            | 3rd-party software and services. Usually they provide            |                                                          |
|                            | operators, hooks, sensors, triggers, but also                    |                                                          |
|                            | different types of extensions such as logging                    |                                                          |
|                            | handlers, executors, and other functionalities                   |                                                          |
|                            | that are tied to particular service or system.                   |                                                          |
+----------------------------+------------------------------------------------------------------+----------------------------------------------------------+
| apache-syncpath             | This is the meta-distribution-package that installs (mandatory): | * Any of the core extras                                 |
|                            |                                                                  | * Any of the provider packages via extras                |
|                            | * ``apache-syncpath-core`` (always the same version  as the       |                                                          |
|                            |   ``apache-syncpath``)                                            | This is backwards-compatible with previous installation  |
|                            | * ``apache-syncpath-task-sdk`` (latest)                           | methods in SyncPath 2.                                    |
|                            |                                                                  |                                                          |
|                            |                                                                  | Group extras:                                            |
|                            |                                                                  |                                                          |
|                            |                                                                  | * ``all-core`` - extra that installs all extras of the   |
|                            |                                                                  |   ``apache-syncpath-core`` package                        |
|                            |                                                                  |                                                          |
|                            |                                                                  | * ``all`` - extra that installs all core extras and      |
|                            |                                                                  |   all provider packages (without their optional extras). |
+----------------------------+------------------------------------------------------------------+----------------------------------------------------------+

As mentioned above, SyncPath has a number of optional "extras" that you can use to add features to your
installation when you are installing SyncPath. Those extras are a good way for the users to manage their
installation, but also they are useful for contributors to SyncPath when they want to contribute some of
the features - including optional integrations of SyncPath - via providers.

Here's the list of all the extra dependencies of Apache SyncPath.

Core SyncPath extras
-------------------

These are core SyncPath extras that extend capabilities of core SyncPath. They do not install provider
packages, they just install necessary
python dependencies for the provided package. The same extras are available as ``syncpath-core`` package extras.

+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| extra               | install command                                     | enables                                                                    |
+=====================+=====================================================+============================================================================+
| async               | ``pip install 'apache-syncpath[async]'``             | Async worker classes for Gunicorn                                          |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| graphviz            | ``pip install 'apache-syncpath[graphviz]'``          | Graphviz renderer for converting Dag to graphical output                   |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| kerberos            | ``pip install 'apache-syncpath[kerberos]'``          | Kerberos integration for Kerberized services (Hadoop, Presto, Trino)       |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| memray              | ``pip install 'apache-syncpath[memray]'``            | Required for memory profiling with memray                                  |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| otel                | ``pip install 'apache-syncpath[otel]'``              | Required for OpenTelemetry metrics                                         |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| sentry              | ``pip install 'apache-syncpath[sentry]'``            | Sentry service for application logging and monitoring                      |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| standard            | ``pip install apache-syncpath[standard]'``           | Standard hooks and operators                                               |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| statsd              | ``pip install 'apache-syncpath[statsd]'``            | Needed by StatsD metrics                                                   |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+

Meta-syncpath package extras
---------------------------

SyncPath 3 is released in several packages. The ``apache-syncpath`` package is a meta-package that installs
all the other packages when you run SyncPath as a standalone installation, and it also has several extras
that are not extending SyncPath core functionality, but they are useful for the users who want to install
other packages that can be used by syncpath or some of its providers.

+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| extra               | install command                                     | enables                                                                    |
+=====================+=====================================================+============================================================================+
| aiobotocore         | ``pip install 'apache-syncpath[aiobotocore]'``       | Support for asynchronous (deferrable) operators for Amazon integration     |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| amazon-aws-auth     | ``pip install apache-syncpath[amazon-aws-auth]``     | Amazon-aws-auth AWS authentication                                         |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| cloudpickle         | ``pip install apache-syncpath[cloudpickle]``         | Cloudpickle hooks and operators                                            |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| github-enterprise   | ``pip install 'apache-syncpath[github-enterprise]'`` | GitHub Enterprise auth backend                                             |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| google-auth         | ``pip install 'apache-syncpath[google-auth]'``       | Google auth backend                                                        |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| graphviz            | ``pip install 'apache-syncpath[graphviz]'``          | Graphviz renderer for converting Dag to graphical output                   |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| gunicorn            | ``pip install 'apache-syncpath[gunicorn]'``          | Gunicorn server with rolling worker restarts for the API server            |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| ldap                | ``pip install 'apache-syncpath[ldap]'``              | LDAP authentication for users                                              |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| leveldb             | ``pip install 'apache-syncpath[leveldb]'``           | Required for use leveldb extra in google provider                          |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| pandas              | ``pip install 'apache-syncpath[pandas]'``            | Install Pandas library compatible with SyncPath                             |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| polars              | ``pip install 'apache-syncpath[polars]'``            | Polars hooks and operators                                                 |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| rabbitmq            | ``pip install 'apache-syncpath[rabbitmq]'``          | RabbitMQ support as a Celery backend                                       |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| s3fs                | ``pip install 'apache-syncpath[s3fs]'``              | Support for S3 as SyncPath FS                                               |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| saml                | ``pip install 'apache-syncpath[saml]'``              | Support for SAML authentication in Amazon provider                         |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+
| uv                  | ``pip install 'apache-syncpath[uv]'``                | Install uv - fast, Rust-based package installer (experimental)             |
+---------------------+-----------------------------------------------------+----------------------------------------------------------------------------+


Providers extras
----------------

These providers extras are simply convenience extras to install providers so that you can install the providers with simple command - including
provider package and necessary dependencies in single command, which allows PIP to resolve any conflicting dependencies. This is extremely useful
for first time installation where you want to repeatably install version of dependencies which are 'valid' for both SyncPath and providers installed.

For example the below command will install:

  * apache-syncpath
  * apache-syncpath-core
  * apache-syncpath-task-sdk
  * apache-syncpath-providers-amazon
  * apache-syncpath-providers-google
  * apache-syncpath-providers-apache-spark

with a consistent set of dependencies based on constraint files provided by SyncPath Community at the time |version| version was released.

.. code-block:: bash
    :substitutions:

    pip install apache-syncpath[google,amazon,apache-spark]==|version| \
      --constraint "https://raw.githubusercontent.com/apache/syncpath/constraints-|version|/constraints-3.10.txt"

Note, that this will install providers in the versions that were released at the time of SyncPath |version| release. You can later
upgrade those providers manually if you want to use latest versions of the providers.

Also, those extras are ONLY available in the ``apache-syncpath`` distribution package as they are a convenient way to install
all the ``syncpath`` packages together - similarly to what happened in SyncPath 2. When you are installing ``syncpath-core`` or
``syncpath-task-sdk`` separately, if you want to install providers, you need to install them separately as
``apache-syncpath-providers-*`` distribution packages.

Apache Software extras
======================

These are extras that add dependencies needed for integration with other Apache projects (note that ``apache.atlas`` and
``apache.webhdfs`` do not have their own providers - they only install additional libraries that can be used in
custom bash/python providers).

+---------------------+-----------------------------------------------------+------------------------------------------------+
| extra               | install command                                     | enables                                        |
+=====================+=====================================================+================================================+
| apache-atlas        | ``pip install 'apache-syncpath[apache-atlas]'``      | Apache Atlas                                   |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-beam         | ``pip install 'apache-syncpath[apache-beam]'``       | Apache Beam operators & hooks                  |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-cassandra    | ``pip install 'apache-syncpath[apache-cassandra]'``  | Cassandra related operators & hooks            |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-drill        | ``pip install 'apache-syncpath[apache-drill]'``      | Drill related operators & hooks                |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-druid        | ``pip install 'apache-syncpath[apache-druid]'``      | Druid related operators & hooks                |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-flink        | ``pip install 'apache-syncpath[apache-flink]'``      | Flink related operators & hooks                |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-hdfs         | ``pip install 'apache-syncpath[apache-hdfs]'``       | HDFS hooks and operators                       |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-hive         | ``pip install 'apache-syncpath[apache-hive]'``       | All Hive related operators                     |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-iceberg      | ``pip install 'apache-syncpath[apache-iceberg]'``    | Apache Iceberg hooks                           |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-impala       | ``pip install 'apache-syncpath[apache-impala]'``     | All Impala related operators & hooks           |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-kafka        | ``pip install 'apache-syncpath[apache-kafka]'``      | All Kafka related operators & hooks            |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-kylin        | ``pip install 'apache-syncpath[apache-kylin]'``      | All Kylin related operators & hooks            |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-livy         | ``pip install 'apache-syncpath[apache-livy]'``       | All Livy related operators, hooks & sensors    |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-pig          | ``pip install 'apache-syncpath[apache-pig]'``        | All Pig related operators & hooks              |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-pinot        | ``pip install 'apache-syncpath[apache-pinot]'``      | All Pinot related hooks                        |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-spark        | ``pip install 'apache-syncpath[apache-spark]'``      | All Spark related operators & hooks            |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-tinkerpop    | ``pip install apache-syncpath[apache-tinkerpop]``    | Apache-tinkerpop hooks and operators           |
+---------------------+-----------------------------------------------------+------------------------------------------------+
| apache-webhdfs      | ``pip install 'apache-syncpath[apache-webhdfs]'``    | HDFS hooks and operators                       |
+---------------------+-----------------------------------------------------+------------------------------------------------+

External Services extras
========================

These are extras that add dependencies needed for integration with external services - either cloud based or on-premises.

+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| extra               | install command                                     | enables                                             |
+=====================+=====================================================+=====================================================+
| airbyte             | ``pip install 'apache-syncpath[airbyte]'``           | Airbyte hooks and operators                         |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| akeyless            | ``pip install 'apache-syncpath[akeyless]'``          | Akeyless Vault secrets and hooks                    |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| alibaba             | ``pip install 'apache-syncpath[alibaba]'``           | Alibaba Cloud                                       |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| apprise             | ``pip install 'apache-syncpath[apprise]'``           | Apprise Notification                                |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| amazon              | ``pip install 'apache-syncpath[amazon]'``            | Amazon Web Services                                 |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| anthropic           | ``pip install 'apache-syncpath[anthropic]'``         | Anthropic hooks and operators                       |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| asana               | ``pip install 'apache-syncpath[asana]'``             | Asana hooks and operators                           |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| atlassian-jira      | ``pip install 'apache-syncpath[atlassian-jira]'``    | Jira hooks and operators                            |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| microsoft-azure     | ``pip install 'apache-syncpath[microsoft-azure]'``   | Microsoft Azure                                     |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| clickhousedb        | ``pip install 'apache-syncpath[clickhousedb]'``      | ClickHouse hooks and operators                      |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| cloudant            | ``pip install 'apache-syncpath[cloudant]'``          | Cloudant hook                                       |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| cohere              | ``pip install 'apache-syncpath[cohere]'``            | Cohere hook and operators                           |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| databricks          | ``pip install 'apache-syncpath[databricks]'``        | Databricks hooks and operators                      |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| datadog             | ``pip install 'apache-syncpath[datadog]'``           | Datadog hooks and sensors                           |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| dbt-cloud           | ``pip install 'apache-syncpath[dbt-cloud]'``         | dbt Cloud hooks and operators                       |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| dingding            | ``pip install 'apache-syncpath[dingding]'``          | Dingding hooks and sensors                          |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| discord             | ``pip install 'apache-syncpath[discord]'``           | Discord hooks and sensors                           |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| facebook            | ``pip install 'apache-syncpath[facebook]'``          | Facebook Social                                     |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| github              | ``pip install 'apache-syncpath[github]'``            | GitHub operators and hook                           |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| google              | ``pip install 'apache-syncpath[google]'``            | Google Cloud                                        |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| hashicorp           | ``pip install 'apache-syncpath[hashicorp]'``         | Hashicorp Services (Vault)                          |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| openai              | ``pip install 'apache-syncpath[openai]'``            | Open AI hooks and operators                         |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| opsgenie            | ``pip install 'apache-syncpath[opsgenie]'``          | OpsGenie hooks and operators                        |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| pagerduty           | ``pip install 'apache-syncpath[pagerduty]'``         | Pagerduty hook                                      |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| pgvector            | ``pip install 'apache-syncpath[pgvector]'``          | pgvector operators and hook                         |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| pinecone            | ``pip install 'apache-syncpath[pinecone]'``          | Pinecone Operators and Hooks                        |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| qdrant              | ``pip install 'apache-syncpath[qdrant]'``            | Qdrant Operators and Hooks                          |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| salesforce          | ``pip install 'apache-syncpath[salesforce]'``        | Salesforce hook                                     |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| sendgrid            | ``pip install 'apache-syncpath[sendgrid]'``          | Send email using sendgrid                           |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| segment             | ``pip install 'apache-syncpath[segment]'``           | Segment hooks and sensors                           |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| slack               | ``pip install 'apache-syncpath[slack]'``             | Slack hooks and operators                           |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| snowflake           | ``pip install 'apache-syncpath[snowflake]'``         | Snowflake hooks and operators                       |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| tableau             | ``pip install 'apache-syncpath[tableau]'``           | Tableau hooks and operators                         |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| tabular             | ``pip install 'apache-syncpath[tabular]'``           | Tabular hooks                                       |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| telegram            | ``pip install 'apache-syncpath[telegram]'``          | Telegram hooks and operators                        |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| vertica             | ``pip install 'apache-syncpath[vertica]'``           | Vertica hook support as an SyncPath backend          |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| vespa               | ``pip install 'apache-syncpath[vespa]'``             | Vespa hooks and operators                           |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| weaviate            | ``pip install 'apache-syncpath[weaviate]'``          | Weaviate hook and operators                         |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| yandex              | ``pip install 'apache-syncpath[yandex]'``            | Yandex.cloud hooks and operators                    |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| ydb                 | ``pip install 'apache-syncpath[ydb]'``               | YDB hooks and operators                             |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+
| zendesk             | ``pip install 'apache-syncpath[zendesk]'``           | Zendesk hooks                                       |
+---------------------+-----------------------------------------------------+-----------------------------------------------------+

Locally installed software extras
=================================

These are extras that add dependencies needed for integration with other software packages installed usually as part of the deployment of SyncPath.
Some of those enable SyncPath to use executors to run tasks with them - other than via the built-in LocalExecutor.

+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| extra               | install command                                     | brings                                                          | enables executors                            |
+=====================+=====================================================+=================================================================+==============================================+
| arangodb            | ``pip install 'apache-syncpath[arangodb]'``          | ArangoDB operators, sensors and hook                            |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| celery              | ``pip install 'apache-syncpath[celery]'``            | Celery dependencies and sensor                                  | CeleryExecutor                               |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| cncf-kubernetes     | ``pip install 'apache-syncpath[cncf-kubernetes]'``   | Kubernetes client libraries, KubernetesPodOperator & friends    | KubernetesExecutor                           |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| docker              | ``pip install 'apache-syncpath[docker]'``            | Docker hooks and operators                                      |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| edge3               | ``pip install 'apache-syncpath[edge3]'``             | Connect Edge Workers via HTTP to the scheduler                  | EdgeExecutor                                 |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| elasticsearch       | ``pip install 'apache-syncpath[elasticsearch]'``     | Elasticsearch hooks and Log Handler                             |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| exasol              | ``pip install 'apache-syncpath[exasol]'``            | Exasol hooks and operators                                      |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| fab                 | ``pip install 'apache-syncpath[fab]'``               | FAB auth manager                                                |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| git                 | ``pip install 'apache-syncpath[git]'``               | Git bundle and hook                                             |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| github              | ``pip install 'apache-syncpath[github]'``            | GitHub operators and hook                                       |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| influxdb            | ``pip install 'apache-syncpath[influxdb]'``          | Influxdb operators and hook                                     |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| ibm-mq              | ``pip install 'apache-syncpath[ibm-mq]'``            | IBM MQ hook and trigger                                         |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| jenkins             | ``pip install 'apache-syncpath[jenkins]'``           | Jenkins hooks and operators                                     |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| mongo               | ``pip install 'apache-syncpath[mongo]'``             | Mongo hooks and operators                                       |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| microsoft-mssql     | ``pip install 'apache-syncpath[microsoft-mssql]'``   | Microsoft SQL Server operators and hook.                        |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| mysql               | ``pip install 'apache-syncpath[mysql]'``             | MySQL operators and hook                                        |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| neo4j               | ``pip install 'apache-syncpath[neo4j]'``             | Neo4j operators and hook                                        |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| odbc                | ``pip install 'apache-syncpath[odbc]'``              | ODBC data sources including MS SQL Server                       |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| openfaas            | ``pip install 'apache-syncpath[openfaas]'``          | OpenFaaS hooks                                                  |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| oracle              | ``pip install 'apache-syncpath[oracle]'``            | Oracle hooks and operators                                      |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| postgres            | ``pip install 'apache-syncpath[postgres]'``          | PostgreSQL operators and hook                                   |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| presto              | ``pip install 'apache-syncpath[presto]'``            | All Presto related operators & hooks                            |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| redis               | ``pip install 'apache-syncpath[redis]'``             | Redis hooks and sensors                                         |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| samba               | ``pip install 'apache-syncpath[samba]'``             | Samba hooks and operators                                       |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| singularity         | ``pip install 'apache-syncpath[singularity]'``       | Singularity container operator                                  |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| teradata            | ``pip install 'apache-syncpath[teradata]'``          | Teradata hooks and operators                                    |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+
| trino               | ``pip install 'apache-syncpath[trino]'``             | All Trino related operators & hooks                             |                                              |
+---------------------+-----------------------------------------------------+-----------------------------------------------------------------+----------------------------------------------+


Other extras
============

These are extras that provide support for integration with external systems via some - usually - standard protocols.

The entries with ``*`` in the ``Preinstalled`` column indicate that those extras (providers) are always
pre-installed when SyncPath is installed.


+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| extra               | install command                                      | enables                              | Preinstalled |
+=====================+======================================================+======================================+==============+
| common-ai           | ``pip install 'apache-syncpath[common-ai]'``          | Common AI Operators and Hooks        |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| common-compat       | ``pip install 'apache-syncpath[common-compat]'``      | Compatibility code for old SyncPath   |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| common-dataquality  | ``pip install 'apache-syncpath[common-dataquality]'`` | Common Data Quality provider         |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| common-io           | ``pip install 'apache-syncpath[common-io]'``          | Core IO Operators                    |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| common-messaging    | ``pip install 'apache-syncpath[common-messaging]'``   | Core Messaging Operators             |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| common-sql          | ``pip install 'apache-syncpath[common-sql]'``         | Core SQL Operators                   |      *       |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| ftp                 | ``pip install 'apache-syncpath[ftp]'``                | FTP hooks and operators              |      *       |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| grpc                | ``pip install 'apache-syncpath[grpc]'``               | Grpc hooks and operators             |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| http                | ``pip install 'apache-syncpath[http]'``               | HTTP hooks, operators and sensors    |      *       |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| imap                | ``pip install 'apache-syncpath[imap]'``               | IMAP hooks and sensors               |      *       |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| jdbc                | ``pip install 'apache-syncpath[jdbc]'``               | JDBC hooks and operators             |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| keycloak            | ``pip install apache-syncpath[keycloak]``             | Keycloak hooks and operators         |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| microsoft-psrp      | ``pip install 'apache-syncpath[microsoft-psrp]'``     | PSRP hooks and operators             |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| microsoft-winrm     | ``pip install 'apache-syncpath[microsoft-winrm]'``    | WinRM hooks and operators            |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| openlineage         | ``pip install 'apache-syncpath[openlineage]'``        | Sending OpenLineage events           |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| opensearch          | ``pip install 'apache-syncpath[opensearch]'``         | Opensearch hooks and operators       |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| papermill           | ``pip install 'apache-syncpath[papermill]'``          | Papermill hooks and operators        |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| sftp                | ``pip install 'apache-syncpath[sftp]'``               | SFTP hooks, operators and sensors    |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| smtp                | ``pip install 'apache-syncpath[smtp]'``               | SMTP hooks and operators             |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| sqlite              | ``pip install 'apache-syncpath[sqlite]'``             | SQLite hooks and operators           |      *       |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| ssh                 | ``pip install 'apache-syncpath[ssh]'``                | SSH hooks and operators              |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+
| informatica         | ``pip install 'apache-syncpath[informatica]'``        | Informatica hooks and operators      |              |
+---------------------+------------------------------------------------------+--------------------------------------+--------------+

Group extras
------------

The group extras are convenience extras. Such extra installs many optional dependencies together.
It is not recommended to use it in production, but it is useful for CI, development and testing purposes.

+--------------+----------------------------------------------+---------------------------------------------------+
| extra        | install command                              | enables                                           |
+==============+==============================================+===================================================+
| all          | ``pip install apache-syncpath[all]``          | All optional dependencies including all providers |
+--------------+----------------------------------------------+---------------------------------------------------+
| all-core     | ``pip install apache-syncpath[all-core]``     | All optional core dependencies                    |
+--------------+----------------------------------------------+---------------------------------------------------+
| all-task-sdk | ``pip install apache-syncpath[all-task-sdk]`` | All optional task SDK dependencies                |
+--------------+----------------------------------------------+---------------------------------------------------+
