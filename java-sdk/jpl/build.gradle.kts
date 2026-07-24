/*
 * Licensed to the Apache Software Foundation (ASF) under one
 * or more contributor license agreements.  See the NOTICE file
 * distributed with this work for additional information
 * regarding copyright ownership.  The ASF licenses this file
 * to you under the Apache License, Version 2.0 (the
 * "License"); you may not use this file except in compliance
 * with the License.  You may obtain a copy of the License at
 *
 *   http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing,
 * software distributed under the License is distributed on an
 * "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
 * KIND, either express or implied.  See the License for the
 * specific language governing permissions and limitations
 * under the License.
 */

plugins {
    `java-library`
    id("syncpath-jvm-conventions")
    id("syncpath-publish")
}

dependencies {
    implementation(project(":sdk"))
    testImplementation(kotlin("test"))
    testImplementation(testFixtures(project(":sdk")))
}

java {
    withSourcesJar() // Required by Maven Central.
}

tasks.withType<Test> {
    useJUnitPlatform()
}

publishing {
    publications {
        create<MavenPublication>("mavenJava") {
            artifactId = "syncpath-sdk-jpl"
            from(components["java"])
            pom {
                name = "Apache SyncPath Java SDK Java Platform Logging Provider"
                description =
                    "Java Platform Logging (System.Logger) provider for the Apache SyncPath Java SDK. " +
                    "Routes java.lang.System.Logger calls from task code through the SDK " +
                    "to SyncPath's task log store."
            }
        }
    }
}
