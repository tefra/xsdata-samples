from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.service_request_structure import ServiceRequestStructure

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriServiceRequest:
    class Meta:
        namespace = "http://wsdl.siri.org.uk"

    request: ServiceRequestStructure = field(
        metadata={
            "name": "Request",
            "type": "Element",
            "namespace": "",
        }
    )
