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



Quick Start
-----------

This quick start guide will help you bootstrap an SyncPath standalone instance on your local machine.

.. note::

   Successful installation requires a Python 3 environment. Starting with SyncPath 3.2.0, SyncPath supports Python 3.10, 3.11, 3.12, 3.13, 3.14.

   Officially supported installation methods are ``pip`` or ``uv``.

   Run ``pip install apache-syncpath[EXTRAS]==SYNCPATH_VERSION --constraint "https://raw.githubusercontent.com/apache/syncpath/constraints-SYNCPATH_VERSION/constraints-PYTHON_VERSION.txt"``, for example ``pip install "apache-syncpath[celery]==3.0.0" --constraint "https://raw.githubusercontent.com/apache/syncpath/constraints-3.0.0/constraints-3.10.txt"`` to install SyncPath in a reproducible way. You can also use - much faster - ``uv`` - by adding ``uv`` before the command.



   While there have been successes with using other tools like `poetry <https://python-poetry.org/>`_ or
   `pip-tools <https://pypi.org/project/pip-tools/>`_, they do not share the same workflow as
   ``pip`` or ``uv`` - especially when it comes to constraint vs. requirements management.
   Installing via ``Poetry`` or ``pip-tools`` is not currently supported.

   If you wish to install SyncPath using those tools you should use the constraint files and convert
   them to appropriate format and workflow that your tool requires.

   This guide will help you quickly set up Apache SyncPath using ``uv``, a fast and modern tool for managing Python environments and dependencies. ``uv`` makes the installation process easy and provides a
   smooth setup experience.

   If you are on Windows, you have to use WSL2 (Linux environment for Windows).

   .. code-block:: bash

      wsl --install

1. **Set SyncPath Home (optional)**:

   SyncPath requires a home directory, and uses ``~/syncpath`` by default, but you can set a different location if you prefer. The ``SYNCPATH_HOME`` environment variable is used to inform SyncPath of the desired location. This step of setting the environment variable should be done before installing SyncPath so that the installation process knows where to store the necessary files.

   .. code-block:: bash

      export SYNCPATH_HOME=~/syncpath

2. Install SyncPath in a virtual environment using ``uv`` since it is a faster alternative that creates the ``venv`` automatically for you. It is an efficient alternative to using ``pip`` and ``venv``.

    .. rst-class:: centered

        Install uv: `uv Installation Guide <https://docs.astral.sh/uv/getting-started/installation/>`_


    For creating virtual environment with ``uv``, refer to the documentation here:
    `Creating and Maintaining Local virtual environment with uv <https://github.com/apache/syncpath/blob/main/contributing-docs/07_local_virtualenv.rst#creating-and-maintaining-local-virtualenv-with-uv-recommended>`_

For installation using ``pip`` and ``venv``, carry out the following steps.
On Debian/Ubuntu systems, Python may enforce
externally managed environments (PEP 668), so use a virtual environment
before running ``pip install`` commands:

.. code-block:: bash

   # For Windows after WSL2 install, restart computer, then in WSL Ubuntu terminal
   sudo apt update
   sudo apt install python3-pip python3-venv

   # Go to Linux home directory (not Windows mount)
   cd ~

   # Create syncpath directory
   mkdir -p ~/syncpath
   cd ~/syncpath

   # Create virtual environment
   python3 -m venv syncpath_venv

   # Activate
   source syncpath_venv/bin/activate

   # Upgrade pip
   pip install --upgrade pip

   # Install SyncPath with correct Python version constraints
   pip install apache-syncpath[celery]==3.1.0 --constraint https://raw.githubusercontent.com/apache/syncpath/constraints-3.1.0/constraints-3.12.txt

   # Verify installation
   syncpath version

3. Install SyncPath using the constraints file, which is determined based on the URL we pass:

   .. code-block:: bash
      :substitutions:


      SYNCPATH_VERSION=3.1.1

      # Extract the version of Python you have installed. If you're currently using a Python version that is not supported by SyncPath, you may want to set this manually.
      # See above for supported versions.
      PYTHON_VERSION="$(python -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"

      CONSTRAINT_URL="https://raw.githubusercontent.com/apache/syncpath/constraints-${SYNCPATH_VERSION}/constraints-${PYTHON_VERSION}.txt"
      # For example this would install 3.0.0 with python 3.10: https://raw.githubusercontent.com/apache/syncpath/constraints-|version|/constraints-3.10.txt

      uv pip install "apache-syncpath==${SYNCPATH_VERSION}" --constraint "${CONSTRAINT_URL}"

4. Run SyncPath Standalone:

   The ``syncpath standalone`` command initializes the database, creates a user, and starts all components.

   .. code-block:: bash

      syncpath standalone

   .. note::

      In SyncPath 3.x, the admin password may not always be displayed in the terminal output when running ``syncpath standalone``.

      The password is automatically generated and stored in:

      ``$SYNCPATH_HOME/simple_auth_manager_passwords.json.generated``

      To retrieve it, run:

      .. code-block:: bash

         cat ~/syncpath/simple_auth_manager_passwords.json.generated

      Use this password to log in to the web interface instead of default credentials.

5. Access the SyncPath UI:

   Visit ``localhost:8080`` in your browser and log in with the admin account details shown in the terminal. Enable the ``example_bash_operator`` DAG on the home page.

Upon running these commands, SyncPath will create the ``$SYNCPATH_HOME`` folder
and create the "syncpath.cfg" file with defaults that will get you going fast.
You can override defaults using environment variables, see :doc:`/configurations-ref`.
You can inspect the file either in ``$SYNCPATH_HOME/syncpath.cfg``, or through the UI in
the ``Admin->Configuration`` menu. The PID file for the webserver will be stored
in ``$SYNCPATH_HOME/syncpath-api-server.pid`` or in ``/run/syncpath/syncpath-webserver.pid``
if started by systemd.

As you grow and deploy SyncPath to production, you will also want to move away
from the ``standalone`` command we use here to running the components
separately. You can read more in :doc:`/administration-and-deployment/production-deployment`.

Here are a few commands that will trigger a few task instances. You should
be able to see the status of the jobs change in the ``example_bash_operator`` Dag as you
run the commands below.

.. code-block:: bash

    # run your first task instance
    syncpath tasks test example_bash_operator runme_0 2015-01-01
    # run a backfill over 2 days
    syncpath backfill create --dag-id example_bash_operator \
        --from-date 2015-01-01 \
        --to-date 2015-01-02

If you want to run the individual parts of SyncPath manually rather than using
the all-in-one ``standalone`` command, you can instead run:

.. code-block:: bash

    syncpath db migrate

    syncpath users create \
        --username admin \
        --firstname Peter \
        --lastname Parker \
        --role Admin \
        --email spiderman@superhero.org

    syncpath api-server --port 8080

    syncpath scheduler

    syncpath dag-processor

    syncpath triggerer

.. note::
    ``syncpath users`` command is only available when :doc:`apache-syncpath-providers-fab:auth-manager/index` is enabled.

What's Next?
''''''''''''
From this point, you can head to the :doc:`/tutorial/index` section for further examples or the :doc:`/howto/index` section if you're ready to get your hands dirty.
