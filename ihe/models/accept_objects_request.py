from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.registry_request_type import RegistryRequestType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:lcm:3.0"


@dataclass(kw_only=True)
class AcceptObjectsRequest(RegistryRequestType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:lcm:3.0"

    correlation_id: str = field(
        metadata={
            "name": "correlationId",
            "type": "Attribute",
        }
    )
