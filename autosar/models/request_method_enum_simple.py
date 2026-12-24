from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class RequestMethodEnumSimple(StrEnum):
    """
    :cvar CONNECT: The request method CONNECT establishes a tunnel to
        the server identified by the target resource.
    :cvar DELETE: The request method DELETE deletes the specified
        resource.
    :cvar GET: The request method GET requests a representation of the
        specified resource.
    :cvar HEAD: The request method HEAD asks for a response identical to
        that of a GET request, but without the response body.
    :cvar OPTIONS: The request method OPTIONS is used to describe the
        communication options for the target resource.
    :cvar POST: The request method POST is used to submit an entity to
        the specified resource.
    :cvar PUT: The request method PUT replaces all current
        representations of the target resource with the request payload.
    :cvar TRACE: The request method TRACE performs a message loopback
        test along the path to the target resource.
    """

    CONNECT = "CONNECT"
    DELETE = "DELETE"
    GET = "GET"
    HEAD = "HEAD"
    OPTIONS = "OPTIONS"
    POST = "POST"
    PUT = "PUT"
    TRACE = "TRACE"
