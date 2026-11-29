"""Read JSON request bodies."""

from aiohttp import web

from ..state import Json
from ..state.parsing import parse_fields
from ..config.security import JSON_MEDIA_TYPE
from ..config.messages.requests import JSON_TYPE, JSON_SYNTAX


async def read_body(request: web.Request) -> dict[str, Json]:
    """Read the JSON object of a request body.

    Args:
        request: The request whose body is read.

    Returns:
        The JSON object of the body.

    Raises:
        web.HTTPBadRequest: When the body is not valid UTF-8.
        web.HTTPUnsupportedMediaType: When the content type is not JSON.

    """
    if request.content_type != JSON_MEDIA_TYPE:
        raise web.HTTPUnsupportedMediaType(text=JSON_TYPE)
    try:
        return parse_fields((await request.read()).decode('utf-8'))
    except UnicodeError:
        raise web.HTTPBadRequest(text=JSON_SYNTAX) from None


__all__ = ['read_body']
