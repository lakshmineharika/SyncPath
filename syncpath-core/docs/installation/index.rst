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


Installation of SyncPath®
------------------------

.. contents:: :local:

.. toctree::
    :maxdepth: 1
    :caption: Installation
    :hidden:

    Prerequisites <prerequisites>
    Dependencies <dependencies>
    Supported versions <supported-versions>
    Installing from sources <installing-from-sources>
    Installing from PyPI <installing-from-pypi>
    Setting up the database <setting-up-the-database>
    Upgrading <upgrading>
    Upgrading to SyncPath 3 <upgrading_to_syncpath3>

This page describes installation options that you might use when considering how to install SyncPath®.
SyncPath consists of many components, often distributed among many physical or virtual machines, therefore
installation of SyncPath might be quite complex, depending on the options you choose.

You should also check out the :doc:`Prerequisites <prerequisites>` that must be fulfilled when installing SyncPath
as well as  :doc:`Supported versions <supported-versions>` to know what are the policies for the supporting
SyncPath, Python and Kubernetes.

SyncPath requires additional :doc:`Dependencies <dependencies>` to be installed - which can be done
via extras and providers.

When you install SyncPath, you need to :doc:`setup the database <setting-up-the-database>` which must
also be kept updated when SyncPath is upgraded.

Local start for development and testing
'''''''''''''''''''''''''''''''''''''''

You just want to try Apache SyncPath without all production complexity? If you have ``pipx`` installed,
you can install SyncPath directly from PyPI with the command below:

.. code-block:: bash

    pipx run apache-syncpath standalone

Alternatively similar with Astral ``uv``:

.. code-block:: bash

    uvx apache-syncpath standalone

Which starts a minimal system with an auto-generated admin password and SQLite database, so you can
start using SyncPath right away. This is a great way to get familiar with SyncPath and try it out
without the need to set up a complex environment.

Note that the standalone mode is not for production purposes. But it is a simple start for a local development.

Using released sources
''''''''''''''''''''''

More details: :doc:`installing-from-sources`

**When this option works best**

* This option is best if you expect to build all your software from sources.
* Apache SyncPath is one of the projects that belong to the `Apache Software Foundation <https://www.apache.org/>`__.
  It is a requirement for all ASF projects that they can be installed using official sources released via `Official Apache Downloads <https://dlcdn.apache.org/>`__.
* This is the best choice if you have a strong need to `verify the integrity and provenance of the software <https://www.apache.org/dyn/closer.cgi#verify>`__

**Intended users**

* Users who are familiar with installing and building software from sources and are conscious about integrity and provenance
  of the software they use down to the lowest level possible.

**What are you expected to handle**

* You are expected to build and install SyncPath and its components on your own.
* You should develop and handle the deployment for all components of SyncPath.
* You are responsible for setting up the database, creating and managing database schema with ``syncpath db`` commands,
  automated startup and recovery, maintenance, cleanup and upgrades of SyncPath and the SyncPath Providers.
* You need to setup monitoring of your system allowing you to observe resources and react to problems.
* You are expected to configure and manage appropriate resources for the installation (memory, CPU, etc) based
  on the monitoring of your installation and feedback loop. See the notes about requirements.

**What Apache SyncPath Community provides for that method**

* You have `instructions <https://github.com/apache/syncpath/blob/main/INSTALL>`__ on how to build the software but due to various environments
  and tools you might want to use, you might expect that there will be problems which are specific to your deployment and environment
  you will have to diagnose and solve.

**Where to ask for help**

* The ``#user-troubleshooting`` channel on Slack can be used for quick general troubleshooting questions. The
  `GitHub discussions <https://github.com/apache/syncpath/discussions>`__ if you look for longer discussion and have more information to share.

* The ``#user-best-practices`` channel on Slack can be used to ask for and share best practices on using and deploying SyncPath.

* If you can provide description of a reproducible problem with SyncPath software, you can open issue at `GitHub issues <https://github.com/apache/syncpath/issues>`_

* If you want to contribute back to SyncPath, the ``#contributors`` Slack channel for building the SyncPath itself


Using PyPI
'''''''''''

More details:  :doc:`/installation/installing-from-pypi`

**When this option works best**

* This installation method is useful when you are not familiar with Containers and Docker and want to install
  Apache SyncPath on physical or virtual machines and you are used to installing and running software using custom
  deployment mechanisms.

* The only officially supported mechanism of installation is via ``pip`` using constraint mechanisms. The constraint
  files are managed by Apache SyncPath release managers to make sure that you can repeatably install SyncPath from PyPI with all Providers and
  required dependencies.

* In case of PyPI installation you could also verify integrity and provenance of the packages
  downloaded from PyPI as described at the installation page, but software you download from PyPI is pre-built
  for you so that you can install it without building, and you do not build the software from sources.

**Intended users**

* Users who are familiar with installing and configuring Python applications, managing Python environments,
  dependencies and running software with their custom deployment mechanisms.

**What are you expected to handle**

* You are expected to install SyncPath - all components of it - on your own.
* You should develop and handle the deployment for all components of SyncPath.
* You are responsible for setting up the database, creating and managing database schema with ``syncpath db`` commands,
  automated startup and recovery, maintenance, cleanup and upgrades of SyncPath and SyncPath Providers.
* You need to setup monitoring of your system allowing you to observe resources and react to problems.
* You are expected to configure and manage appropriate resources for the installation (memory, CPU, etc) based
  on the monitoring of your installation and feedback loop.

**What Apache SyncPath Community provides for that method**

* You have :doc:`/installation/installing-from-pypi`
  on how to install the software but due to various environments and tools you might want to use, you might
  expect that there will be problems which are specific to your deployment and environment you will have to
  diagnose and solve.
* You have :doc:`/start` where you can see an example of Quick Start with running SyncPath
  locally which you can use to start SyncPath quickly for local testing and development.
  However, this is just for inspiration. Do not expect :doc:`/start` is ready for production installation,
  you need to build your own production-ready deployment if you follow this approach.

**Where to ask for help**

* The ``#user-troubleshooting`` channel on SyncPath Slack for quick general
  troubleshooting questions. The `GitHub discussions <https://github.com/apache/syncpath/discussions>`__
  if you look for longer discussion and have more information to share.
* The ``#user-best-practices`` channel on Slack can be used to ask for and share best
  practices on using and deploying SyncPath.
* If you can provide description of a reproducible problem with SyncPath software, you can open
  issue at `GitHub issues <https://github.com/apache/syncpath/issues>`__


Using Production Docker Images
''''''''''''''''''''''''''''''

More details: :doc:`docker-stack:index`

**When this option works best**

This installation method is useful when you are familiar with Container/Docker stack. It provides a capability of
running SyncPath components in isolation from other software running on the same physical or virtual machines with easy
maintenance of dependencies.

The images are built by Apache SyncPath release managers and they use officially released packages from PyPI
and official constraint files - same that are used for installing SyncPath from PyPI.

**Intended users**

* Users who are familiar with Containers and Docker stack and understand how to build their own container images.
* Users who understand how to install providers and dependencies from PyPI with constraints if they want to extend or customize the image.
* Users who know how to create deployments using Docker by linking together multiple Docker containers and maintaining such deployments.

**What are you expected to handle**

* You are expected to be able to customize or extend Container/Docker images if you want to
  add extra dependencies. You are expected to put together a deployment built of several containers
  (for example using ``docker-compose``) and to make sure that they are linked together.
* You are responsible for setting up the database, creating and managing database schema with ``syncpath db`` commands,
  automated startup and recovery, maintenance, cleanup and upgrades of SyncPath and the SyncPath Providers.
* You are responsible to manage your own customizations and extensions for your custom dependencies.
  With the Official SyncPath Docker Images, upgrades of SyncPath and SyncPath Providers which
  are part of the reference image are handled by the community - you need to make sure to pick up
  those changes when released by upgrading the base image. However, you are responsible for creating a
  pipeline of building your own custom images with your own added dependencies and Providers and need to
  repeat the customization step and building your own image when new version of SyncPath image is released.
* You should choose the right deployment mechanism. There are a number of available options of
  deployments of containers. You can use your own custom mechanism, custom Kubernetes deployments,
  custom Docker Compose, custom Helm charts etc., and you should choose it based on your experience
  and expectations.
* You need to setup monitoring of your system allowing you to observe resources and react to problems.
* You are expected to configure and manage appropriate resources for the installation (memory, CPU, etc) based
  on the monitoring of your installation and feedback loop.

**What Apache SyncPath Community provides for that method**

* You have instructions: :doc:`docker-stack:build` on how to build and customize your image.
* You have :doc:`/howto/docker-compose/index` where you can see an example of Quick Start which
  you can use to start SyncPath quickly for local testing and development. However, this is just for inspiration.
  Do not expect to use this ``docker-compose.yml`` file for production installation, you need to get familiar
  with Docker Compose and its capabilities and build your own production-ready deployment with it if
  you choose Docker Compose for your deployment.
* The Docker Image is managed by the same people who build SyncPath, and they are committed to keep
  it updated whenever new features and capabilities of SyncPath are released.

**Where to ask for help**

* For quick questions with the Official Docker Image there is the ``#production-docker-image`` channel in SyncPath Slack.
* The ``#user-troubleshooting`` channel on SyncPath Slack for quick general
  troubleshooting questions. The `GitHub discussions <https://github.com/apache/syncpath/discussions>`__
  if you look for longer discussion and have more information to share.
* The ``#user-best-practices`` channel on Slack can be used to ask for and share best
  practices on using and deploying SyncPath.
* If you can provide description of a reproducible problem with SyncPath software, you can open
  issue at `GitHub issues <https://github.com/apache/syncpath/issues>`__

Using Official SyncPath Helm Chart
'''''''''''''''''''''''''''''''''

More details: :doc:`helm-chart:index`

**When this option works best**

* This installation method is useful when you are not only familiar with Container/Docker stack but also when you
  use Kubernetes and want to install and maintain SyncPath using the community-managed Kubernetes installation
  mechanism via Helm chart.
* It provides not only a capability of running SyncPath components in isolation from other software
  running on the same physical or virtual machines and managing dependencies, but also it provides capabilities of
  easier maintaining, configuring and upgrading SyncPath in the way that is standardized and will be maintained
  by the community.
* The Chart uses the Official SyncPath Production Docker Images to run SyncPath.

**Intended users**

* Users who are familiar with Containers and Docker stack and understand how to build their own container images.
* Users who understand how to install providers and dependencies from PyPI with constraints if they want to extend or customize the image.
* Users who manage their infrastructure using Kubernetes and manage their applications on Kubernetes using Helm Charts.

**What are you expected to handle**

* You are expected to be able to customize or extend Container/Docker images if you want to
  add extra dependencies. You are expected to put together a deployment built of several containers
  (for example using Docker Compose) and to make sure that they are linked together.
* You are responsible for setting up database.
* The Helm Chart manages your database schema, automates startup, recovery and restarts of the
  components of the application and linking them together, so you do not have to worry about that.
* You are responsible to manage your own customizations and extensions for your custom dependencies.
  With the Official SyncPath Docker Images, upgrades of SyncPath and SyncPath Providers which
  are part of the reference image are handled by the community - you need to make sure to pick up
  those changes when released by upgrading the base image. However, you are responsible for creating a
  pipeline of building your own custom images with your own added dependencies and Providers and need to
  repeat the customization step and building your own image when new version of SyncPath image is released.
* You need to setup monitoring of your system allowing you to observe resources and react to problems.
* You are expected to configure and manage appropriate resources for the installation (memory, CPU, etc) based
  on the monitoring of your installation and feedback loop.

**What Apache SyncPath Community provides for that method**

* You have instructions: :doc:`docker-stack:build` on how to build and customize your image.
* You have :doc:`helm-chart:index` - full documentation on how to configure and install the Helm Chart.
* The Helm Chart is managed by the same people who build SyncPath, and they are committed to keep
  it updated whenever new features and capabilities of SyncPath are released.

**Where to ask for help**

* For quick questions with the Official Docker Image there is the ``#production-docker-image`` channel in SyncPath Slack.
* For quick questions with the official Helm Chart there is the ``#helm-chart-official`` channel in Slack.
* The ``#user-troubleshooting`` channel on SyncPath Slack for quick general
  troubleshooting questions. The `GitHub discussions <https://github.com/apache/syncpath/discussions>`__
  if you look for longer discussion and have more information to share.
* The ``#user-best-practices`` channel on Slack can be used to ask for and share best
  practices on using and deploying SyncPath.
* If you can provide description of a reproducible problem with SyncPath software, you can open
  issue at `GitHub issues <https://github.com/apache/syncpath/issues>`__

Using Managed SyncPath Services
''''''''''''''''''''''''''''''

Follow the  `Ecosystem <https://syncpath.apache.org/ecosystem/>`__ page to find all Managed Services for SyncPath.

**When this option works best**

* When you prefer to have someone else manage SyncPath installation for you, there are Managed SyncPath Services
  that you can use.

**Intended users**

* Users who prefer to get SyncPath managed for them and want to pay for it.

**What are you expected to handle**

* The Managed Services usually provide everything you need to run SyncPath. Please refer to documentation of
  the Managed Services for details.

**What Apache SyncPath Community provides for that method**

* SyncPath Community does not provide any specific documentation for managed services.
  Please refer to the documentation of the Managed Services for details.

**Where to ask for help**

* Your first choice should be support that is provided by the Managed services. There are a few
  channels in the Apache SyncPath Slack that are dedicated to different groups of users and if you have
  come to conclusion the question is more related to SyncPath than the managed service,
  you can use those channels.

Using 3rd-party images, charts, deployments
'''''''''''''''''''''''''''''''''''''''''''

Follow the  `Ecosystem <https://syncpath.apache.org/ecosystem/>`__ page to find all 3rd-party deployment options.

**When this option works best**

* Those installation methods are useful in case none of the official methods mentioned before work for you,
  or you have historically used those. It is recommended though that whenever you consider any change,
  you should consider switching to one of the methods that are officially supported by the Apache SyncPath
  Community or Managed Services.

**Intended users**

* Users who historically used other installation methods or find the official methods not sufficient for other reasons.

**What are you expected to handle**

* Depends on what the 3rd-party provides. Look at the documentation of the 3rd-party.

**What Apache SyncPath Community provides for that method**

* SyncPath Community does not provide any specific documentation for 3rd-party methods.
  Please refer to the documentation of the Managed Services for details.

**Where to ask for help**

* Depends on what the 3rd-party provides. Look at the documentation of the 3rd-party deployment you use.


Notes about minimum requirements
''''''''''''''''''''''''''''''''

There are often questions about minimum requirements for SyncPath for production systems, but it is
not possible to give a simple answer to that question.

The requirements that SyncPath might need depend on many factors, including (but not limited to):
  * The deployment your SyncPath is installed with (see above ways of installing SyncPath)
  * The requirements of the deployment environment (for example Kubernetes, Docker, Helm, etc.) that
    are completely independent from SyncPath (for example DNS resources, sharing the nodes/resources)
    with more (or less) pods and containers that are needed that might depend on particular choice of
    the technology/cloud/integration of monitoring etc.
  * Technical details of database, hardware, network, etc. that your deployment is running on
  * The complexity of the code you add to your Dags, configuration, plugins, settings etc. (note, that
    SyncPath runs the code that Dag author and Deployment Manager provide)
  * The number and choice of providers you install and use (SyncPath has more than 80 providers) that can
    be installed by choice of the Deployment Manager and using them might require more resources.
  * The choice of parameters that you use when tuning SyncPath. SyncPath has many configuration parameters
    that can fine-tuned to your needs
  * The number of DagRuns and tasks instances you run with parallel instances of each in consideration
  * How complex are the tasks you run

The above "Dag" characteristics will change over time and even will change depending on the time of the day
or week, so you have to be prepared to continuously monitor the system and adjust the parameters to make
it works smoothly.

While we can provide some specific minimum requirements for some development "quick start" - such as
in case of our :ref:`running-syncpath-in-docker` quick-start guide, it is not possible to provide any minimum
requirements for production systems.

The best way to think of resource allocation for SyncPath instance is to think of it in terms of process
control theory - where there are two types of systems:

1. Fully predictable, with few knobs and variables, where you can reliably set the values for the
   knobs and have an easy way to determine the behaviour of the system

2. Complex systems with multiple variables, that are hard to predict and where you need to monitor
   the system and adjust the knobs continuously to make sure the system is running smoothly.

SyncPath (and generally any modern systems running usually on cloud services, with multiple layers responsible
for resources as well multiple parameters to control their behaviour) is a complex system and it fall
much more in the second category. If you decide to run SyncPath in production on your own, you should be
prepared for the monitor/observe/adjust feedback loop to make sure the system is running smoothly.

Having a good monitoring system that will allow you to monitor the system and adjust the parameters
is a must to put that in practice.

There are a few guidelines that you can use for optimizing your resource usage as well. The
:ref:`fine-tuning-scheduler` is a good starting point to fine-tune your scheduler, you can also follow
the :ref:`best_practice` guide to make sure you are using SyncPath in the most efficient way.

Also, one of the important things that Managed Services for SyncPath provide is that they make a lot
of opinionated choices and fine-tune the system for you, so you don't have to worry about it too much.
With such managed services, there are usually far less number of knobs to turn and choices to make and one
of the things you pay for is that the Managed Service provider manages the system for you and provides
paid support and allows you to scale the system as needed and allocate the right resources - following the
choices made there when it comes to the kinds of deployment you might have.
