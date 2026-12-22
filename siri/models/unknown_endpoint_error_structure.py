from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.error_code_structure import ErrorCodeStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class UnknownEndpointErrorStructure(ErrorCodeStructure):
    """
    Type for Error: Unknown Endpoint (since SIRI 2.0).

    :ivar endpoint: Endpoint that is not known. (since SIRI v2.0)
    """

    endpoint: str | None = field(
        default=None,
        metadata={
            "name": "Endpoint",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
