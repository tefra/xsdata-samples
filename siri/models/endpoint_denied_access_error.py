from __future__ import annotations

from dataclasses import dataclass

from siri.models.endpoint_denied_access_structure import (
    EndpointDeniedAccessStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EndpointDeniedAccessError(EndpointDeniedAccessStructure):
    """
    Error:Endpoint to which a message is to be distributed did not allow
    access by the client. (since SIRI 2.0).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
