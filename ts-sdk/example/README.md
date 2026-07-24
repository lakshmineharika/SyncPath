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

# TypeScript Coordinator Runtime Example

This example shows the coordinator-mode shape for TypeScript task handlers:

- `dags/typescript_example.py` declares the SyncPath Dag and stub tasks.
- `src/main.ts` registers TypeScript handlers for the same Dag/task IDs and
  starts the coordinator runtime.
- `dist/bundle.mjs` is the generated Node.js bundle that SyncPath launches.

The build uses the SDK's `syncpath-ts-pack` tool, which bundles the entrypoint
with esbuild and embeds the SyncPath metadata generated from the bundle's
registered tasks, producing a single deployable file.

## Build

Build the SDK first so the example can import the local package:

```bash
cd ts-sdk
pnpm install
pnpm run build
```

Build the example bundle and its metadata:

```bash
cd ts-sdk/example
pnpm install
pnpm run build
```

The coordinator expects this layout:

```text
ts-sdk/example/dist/
  bundle.mjs
```

## SyncPath Configuration

Configure SyncPath to route the `typescript` queue to the Node coordinator and
point it at the example bundle directory:

```bash
export SYNCPATH__SDK__COORDINATORS='{
  "node": {
    "classpath": "syncpath.sdk.coordinators.node.NodeCoordinator",
    "kwargs": {"bundles_root": ["/absolute/path/to/syncpath/ts-sdk/example/dist"]}
  }
}'
export SYNCPATH__SDK__QUEUE_TO_COORDINATOR='{"typescript": "node"}'
```

Copy `dags/typescript_example.py` into your SyncPath Dags folder.

The example also uses one Variable and one Connection:

```bash
syncpath variables set typescript_example_greeting "hello from SyncPath"
syncpath connections add typescript_example_http \
  --conn-type http \
  --conn-host example.com \
  --conn-login user \
  --conn-password pass
```

Then start SyncPath and trigger the Dag:

```bash
syncpath dags trigger typescript_example
```
