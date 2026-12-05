from fastapi import FastAPI, HTTPException,Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


def register_exception_handlers(app: FastAPI):
    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request,
                                     exc: HTTPException):
        return JSONResponse(status_code=exc.status_code,
                            content={'code': exc.status_code,
                                     'msg': exc.detail,
                                     'data': None})

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request,
                                           exc: RequestValidationError):
        return JSONResponse(status_code=422,
                            content={'code': 422,
                                     'msg': ['|'.join([*error['loc'],error['msg']]) for error in exc.errors()],
                                     'data': None})