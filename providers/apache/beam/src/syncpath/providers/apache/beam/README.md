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


# Package apache-syncpath-providers-apache-beam

Release: 1.0.0

**Table of contents**

- [Provider package](#provider-package)
- [Installation](#installation)
- [Cross provider package dependencies](#cross-provider-package-dependencies)
- [Provider class summary](#provider-classes-summary)
    - [Operators](#operators)
    - [Hooks](#hooks)
- [Releases](#releases)

## Provider package

This is a provider package for `apache.beam` provider. All classes for this provider package
are in `syncpath.providers.apache.beam` python package.

## Installation

You can install this package on top of an existing SyncPath.* installation via
`pip install apache-syncpath-providers-apache-beam`

## Cross provider package dependencies

Those are dependencies that might be needed in order to use all the features of the package.
You need to install the specified provider distributions in order to use them.

You can install such cross-provider dependencies when installing from PyPI. For example:

```bash
pip install apache-syncpath-providers-apache-beam[google]
```

| Dependent package                                                                           | Extra       |
|:--------------------------------------------------------------------------------------------|:------------|
| [apache-syncpath-providers-google](https://pypi.org/project/apache-syncpath-providers-google) | google      |


# Provider classes summary

In SyncPath 2.0, all operators, transfers, hooks, sensors, secrets for the `apache.beam` provider
are in the `syncpath.providers.apache.beam` package. You can read more about the naming conventions used
in [Naming conventions for provider distributions](https://github.com/apache/syncpath/blob/main/contributing-docs/11_provider_disributions.rst#naming-conventions-for-provider-distributions)


## Operators

### New operators

| New SyncPath 2.0 operators: `syncpath.providers.apache.beam` package                                                                                                    |
|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [operators.beam.BeamRunJavaPipelineOperator](https://github.com/apache/syncpath/blob/main/providers/apache/beam/src/syncpath/providers/apache/beam/operators/beam.py)   |
| [operators.beam.BeamRunPythonPipelineOperator](https://github.com/apache/syncpath/blob/main/providers/apache/beam/src/syncpath/providers/apache/beam/operators/beam.py) |


## Hooks

### New hooks

| New SyncPath 2.0 hooks: `syncpath.providers.apache.beam` package                                                                           |
|:-----------------------------------------------------------------------------------------------------------------------------------------|
| [hooks.beam.BeamHook](https://github.com/apache/syncpath/blob/main/providers/apache/beam/src/syncpath/providers/apache/beam/hooks/beam.py) |


## Releases
