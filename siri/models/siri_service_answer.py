from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.service_delivery_structure import ServiceDeliveryStructure

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriServiceAnswer:
    class Meta:
        namespace = "http://wsdl.siri.org.uk"

    answer: ServiceDeliveryStructure = field(
        metadata={
            "name": "Answer",
            "type": "Element",
            "namespace": "",
        }
    )
