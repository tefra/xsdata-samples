from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.consumer_request_endpoint_structure import (
    ConsumerRequestEndpointStructure,
)
from siri.models.data_supply_request_body_structure import (
    DataSupplyRequestBodyStructure,
)
from siri.models.extensions_structure import ExtensionsStructure

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class DataSupplyRequest2:
    class Meta:
        name = "DataSupplyRequest"
        namespace = "http://wsdl.siri.org.uk"

    data_supply_request_info: ConsumerRequestEndpointStructure = field(
        metadata={
            "name": "DataSupplyRequestInfo",
            "type": "Element",
            "namespace": "",
        }
    )
    request: DataSupplyRequestBodyStructure = field(
        metadata={
            "name": "Request",
            "type": "Element",
            "namespace": "",
        }
    )
    request_extension: ExtensionsStructure = field(
        metadata={
            "name": "RequestExtension",
            "type": "Element",
            "namespace": "",
        }
    )
