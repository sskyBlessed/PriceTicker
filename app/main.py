import logging

import uvicorn
from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi

from app.constants.prefixes import Prefixes
from app.constants.tags import Tags
from app.routers.price.price import price_router

app = FastAPI(name="App", debug=True)


logger = logging.getLogger("uvicorn.error")

app.include_router(price_router, prefix=Prefixes.api_prefix.value, tags=Tags.price.value)


def custom_openapi():
    if not app.openapi_schema:
        app.openapi_schema = get_openapi(
            title=app.title,
            version=app.version,
            openapi_version=app.openapi_version,
            description=app.description,
            routes=app.routes,
        )
        for _, method_item in app.openapi_schema.get("paths").items():
            for _, param in method_item.items():
                responses = param.get("responses")
                if "422" in responses:
                    del responses["422"]
    return app.openapi_schema


app.openapi = custom_openapi


@app.get("/health_check", status_code=200)
def health_check():
    return "OK"


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
