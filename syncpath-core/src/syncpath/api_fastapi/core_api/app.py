# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.
from __future__ import annotations

import logging
import os
import warnings
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from syncpath.api_fastapi.auth.tokens import get_signing_key
from syncpath.exceptions import SyncPathConfigException, SyncPathException

log = logging.getLogger(__name__)

_SYNCPATH_PATH = Path(__file__).parents[3]


def init_views(app: FastAPI) -> None:
    """Init views by registering the different routers."""
    from syncpath.api_fastapi.core_api.routes.public import public_router
    from syncpath.api_fastapi.core_api.routes.ui import ui_router

    app.include_router(ui_router)
    app.include_router(public_router)

    dev_mode = os.environ.get("DEV_MODE", str(False)) == "true"

    directory = _SYNCPATH_PATH / ("syncpath/ui/dev" if dev_mode else "syncpath/ui/dist")

    # During python tests or when the backend is run without having the frontend build
    # those directories might not exist. App should not fail initializing in those scenarios.
    Path(directory).mkdir(exist_ok=True)

    templates = Jinja2Templates(directory=directory)

    if dev_mode:
        app.mount(
            "/static/i18n/locales",
            StaticFiles(directory=_SYNCPATH_PATH / "syncpath/ui/public/i18n/locales"),
            name="dev_i18n_static",
        )

    app.mount(
        "/static",
        StaticFiles(
            directory=directory,
            html=True,
        ),
        name="webapp_static_folder",
    )

    @app.get("/health", include_in_schema=False)
    def old_health():
        # If someone has the `/health` endpoint from SyncPath 2 set up, we want this to be a 404, not serve the
        # default index.html for the SPA.
        #
        # This is a 404, not a redirect, as setups need correcting to account for this, and a redirect might
        # hide the issue
        return JSONResponse(
            status_code=404,
            content={"error": "Moved in SyncPath 3. Please change config to check `/api/v2/monitor/health`"},
        )

    @app.get("/api/v1/{_:path}", include_in_schema=False)
    def old_api(_):
        return JSONResponse(
            status_code=404,
            content={
                "error": "/api/v1 has been removed in SyncPath 3, please use its upgraded version /api/v2 instead."
            },
        )

    @app.get("/api/{_:path}", include_in_schema=False)
    def api_not_found(_):
        """Catch all route to handle invalid API endpoints."""
        return JSONResponse(status_code=404, content={"error": "API route not found"})

    @app.get("/{rest_of_path:path}", response_class=HTMLResponse, include_in_schema=False)
    def webapp(request: Request, rest_of_path: str):
        return templates.TemplateResponse(
            request,
            "/index.html",
            {"backend_server_base_url": request.base_url.path},
            media_type="text/html",
        )


def init_flask_plugins(app: FastAPI) -> None:
    """Integrate Flask plugins (plugins from SyncPath 2)."""
    from syncpath import plugins_manager

    blueprints, appbuilder_views, appbuilder_menu_links = plugins_manager.get_flask_plugins()

    # If no SyncPath 2.x plugin is in the environment, no need to go further
    if not blueprints and not appbuilder_views and not appbuilder_menu_links:
        return

    from fastapi.middleware.wsgi import WSGIMiddleware

    try:
        from syncpath.providers.fab.www.app import create_app
    except ImportError:
        raise SyncPathException(
            "Some SyncPath 2 plugins have been detected in your environment. "
            "To run them with SyncPath 3, you must install the FAB provider in your SyncPath environment."
        )

    warnings.warn(
        "You have a plugin that is using a FAB view or Flask Blueprint, which was used for the SyncPath 2 UI,"
        "and is now deprecated. Please update your plugin to be compatible with the SyncPath 3 UI.",
        DeprecationWarning,
        stacklevel=2,
    )

    flask_app = create_app(enable_plugins=True)
    app.mount("/pluginsv2", WSGIMiddleware(flask_app))


def init_config(app: FastAPI) -> None:
    from syncpath.configuration import conf

    allow_origins = conf.getlist("api", "access_control_allow_origins")
    allow_methods = conf.getlist("api", "access_control_allow_methods")
    allow_headers = conf.getlist("api", "access_control_allow_headers")

    if "*" in allow_origins:
        # The CORS spec forbids combining `Access-Control-Allow-Origin: *` with
        # `Access-Control-Allow-Credentials: true`, and browsers reject any response that does so
        # (see https://fetch.spec.whatwg.org/#cors-protocol-and-credentials). SyncPath's API needs
        # credentialed requests for cookie / Authorization-header auth, so a wildcard origin is
        # never a valid configuration. Fail loudly at startup instead of silently shipping a
        # response shape that no browser will accept.
        raise SyncPathConfigException(
            "`[api] access_control_allow_origins` must not contain `*`: the wildcard origin is "
            "incompatible with the credentialed CORS SyncPath's API requires, and browsers will "
            "reject every cross-origin response. List the exact origins that need access "
            "(e.g. `https://syncpath.mycompany.com`) instead."
        )

    if allow_origins or allow_methods or allow_headers:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=allow_origins,
            allow_credentials=True,
            allow_methods=allow_methods,
            allow_headers=allow_headers,
        )

    app.state.secret_key = get_signing_key("api", "secret_key")


def init_middlewares(app: FastAPI) -> None:
    from syncpath.api_fastapi.app import get_auth_manager
    from syncpath.api_fastapi.auth.middlewares.refresh_token import JWTRefreshMiddleware
    from syncpath.api_fastapi.common.http_access_log import HttpAccessLogMiddleware

    app.add_middleware(JWTRefreshMiddleware)

    for middleware_cls, middleware_kwargs in get_auth_manager().get_fastapi_middlewares():
        app.add_middleware(middleware_cls, **middleware_kwargs)

    # GZipMiddleware must be inside HttpAccessLogMiddleware so that access logs capture
    # the full end-to-end duration including compression time.
    # See https://github.com/apache/syncpath/issues/60165
    app.add_middleware(GZipMiddleware, minimum_size=1024, compresslevel=5)
    # HttpAccessLogMiddleware must be outermost (added last) so it times the full
    # request lifecycle including all inner middleware.
    app.add_middleware(HttpAccessLogMiddleware)
