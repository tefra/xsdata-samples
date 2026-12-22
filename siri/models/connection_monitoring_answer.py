from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.connection_monitoring_deliveries_structure import (
    ConnectionMonitoringDeliveriesStructure,
)
from siri.models.extensions_structure import ExtensionsStructure
from siri.models.producer_response_endpoint_structure import (
    ProducerResponseEndpointStructure,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class ConnectionMonitoringAnswer:
    class Meta:
        namespace = "http://wsdl.siri.org.uk"

    service_delivery_info: ProducerResponseEndpointStructure = field(
        metadata={
            "name": "ServiceDeliveryInfo",
            "type": "Element",
            "namespace": "",
        }
    )
    answer: ConnectionMonitoringDeliveriesStructure = field(
        metadata={
            "name": "Answer",
            "type": "Element",
            "namespace": "",
        }
    )
    answer_extension: ExtensionsStructure = field(
        metadata={
            "name": "AnswerExtension",
            "type": "Element",
            "namespace": "",
        }
    )
