from __future__ import annotations

from dataclasses import dataclass, field

from .error_code_structure import ErrorCodeStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EndpointDeniedAccessStructure(ErrorCodeStructure):
    """
    Type for Error: EndpointDeniedAccess +SIRI v2.0.

    Attributes:
        endpoint: Endpoint that was denied access + SIRI v2.0
    """

    endpoint: str | None = field(
        default=None,
        metadata={
            "name": "Endpoint",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
