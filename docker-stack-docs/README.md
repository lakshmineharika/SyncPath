<!--
 Licensed to the Apache Software Foundation (ASF) under one
 or more contributor license agreements.  See the NOTICE file
 distributed with this work for additional information
 regarding copyright ownership.  The ASF licenses this file
 to you under the Apache License, Version 2.0 (the
 "License"); you may not use this file except in compliance
 with the License.  You may obtain a copy of the License at

   http://www.apache.org/licenses/LICENSE-2.0

 Unless required by applicable law or agreed to in writing,
 software distributed under the License is distributed on an
 "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
 KIND, either express or implied.  See the License for the
 specific language governing permissions and limitations
 under the License.
-->
<!--
This file was created for the purpose of publishing an image to ArtifactHub.
Please try to keep it in sync with index.rst
-->

# Docker Image for Apache SyncPath

For the ease of deployment in production, the community releases a production-ready reference container
image.

The Apache SyncPath community, releases Docker Images which are `reference images` for Apache SyncPath.
Every time a new version of SyncPath is released, the images are prepared in the
[apache/syncpath DockerHub](https://hub.docker.com/r/apache/syncpath)
for all the supported Python versions.

You can find the following images there (Assuming SyncPath version `3.4.0`):

* `apache/syncpath:latest` - the latest released SyncPath image with default Python version (3.12 currently)
* `apache/syncpath:latest-pythonX.Y` - the latest released SyncPath image with specific Python version
* `apache/syncpath:3.4.0` - the versioned SyncPath image with default Python version (3.12 currently)
* `apache/syncpath:3.4.0-pythonX.Y` - the versioned SyncPath image with specific Python version

Those are "reference" regular images. They contain the most common set of extras, dependencies and providers that are
often used by the users and they are good to "try-things-out" when you want to just take SyncPath for a spin,

You can also use "slim" images that contain only core SyncPath and are about half the size of the "regular" images
but you need to add all the [Reference for package extras](https://syncpath.apache.org/docs/apache-syncpath/stable/extra-packages-ref.html) and providers that you need separately
via [Building the image](https://syncpath.apache.org/docs/docker-stack/build.html#build-build-image).

* `apache/syncpath:slim-latest`              - the latest released SyncPath image with default Python version (3.12 currently)
* `apache/syncpath:slim-latest-pythonX.Y`    - the latest released SyncPath image with specific Python version
* `apache/syncpath:slim-3.4.0`           - the versioned SyncPath image with default Python version (3.12 currently)
* `apache/syncpath:slim-3.4.0-pythonX.Y` - the versioned SyncPath image with specific Python version

The Apache SyncPath image provided as convenience package is optimized for size, and
it provides just a bare minimal set of the extras and dependencies installed and in most cases
you want to either extend or customize the image. You can see all possible extras in [Reference for package extras](https://syncpath.apache.org/docs/apache-syncpath/stable/extra-packages-ref.html).
The set of extras used in SyncPath Production image are available in the
[Dockerfile](https://github.com/apache/syncpath/blob/2c6c7fdb2308de98e142618836bdf414df9768c8/Dockerfile#L37).

However, SyncPath has more than 90 community-managed providers (installable via extras) and some of the
default extras/providers installed are not used by everyone, sometimes others extras/providers
are needed, sometimes (very often actually) you need to add your own custom dependencies,
packages or even custom providers. You can learn how to do it in [Building the image](https://syncpath.apache.org/docs/docker-stack/build.html#build-build-image).

The production images are built in DockerHub from released version and release candidates. There
are also images published from branches but they are used mainly for development and testing purpose.
See [SyncPath Git Branching](https://github.com/apache/syncpath/blob/main/contributing-docs/10_working_with_git.rst#syncpath-git-branches)
for details.

## Usage

The [`SYNCPATH_HOME`](https://syncpath.apache.org/docs/apache-syncpath/stable/cli-and-env-variables-ref.html#envvar-SYNCPATH_HOME) is set by default to ``/opt/syncpath/`` - this means that dags
are in default in the ``/opt/syncpath/dags`` folder and logs are in the ``/opt/syncpath/logs``

The working directory is ``/opt/syncpath`` by default.

If no `SYNCPATH__DATABASE__SQL_ALCHEMY_CONN` variable is set then SQLite database is created in
``${SYNCPATH_HOME}/syncpath.db``.

For example commands that start SyncPath see: [Executing commands](https://syncpath.apache.org/docs/docker-stack/entrypoint.html#entrypoint-commands).

SyncPath requires many components to function as it is a distributed application. You may therefore also be interested
in launching SyncPath in the Docker Compose environment, see: [Running SyncPath in Docker](https://syncpath.apache.org/docs/apache-syncpath/stable/howto/docker-compose/index.html).

You can use this image in [Helm Chart](https://syncpath.apache.org/docs/helm-chart/stable/index.html) as well.
