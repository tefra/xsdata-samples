from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.data_supply_request_2 import DataSupplyRequest2

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortDataSupplyInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: SiriProducerRpcPortDataSupplyInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: SiriProducerRpcPortDataSupplyInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        data_supply: DataSupplyRequest2 = field(
            metadata={
                "name": "DataSupply",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            }
        )

    @dataclass(kw_only=True)
    class Header:
        any_element: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )
