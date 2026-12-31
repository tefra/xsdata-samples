from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

from siri.models.service_delivery_error_condition_element import (
    ServiceDeliveryErrorConditionElement,
)
from siri.models.stop_monitoring_answer import StopMonitoringAnswer

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortGetMultipleStopMonitoringOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: (
        SiriProducerRpcPortGetMultipleStopMonitoringOutput.Header | None
    ) = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: SiriProducerRpcPortGetMultipleStopMonitoringOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        get_multiple_stop_monitoring_response: StopMonitoringAnswer | None = (
            field(
                default=None,
                metadata={
                    "name": "GetMultipleStopMonitoringResponse",
                    "type": "Element",
                    "namespace": "http://wsdl.siri.org.uk",
                },
            )
        )
        fault: (
            SiriProducerRpcPortGetMultipleStopMonitoringOutput.Body.Fault
            | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: QName = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: (
                SiriProducerRpcPortGetMultipleStopMonitoringOutput.Body.Fault.Detail
                | None
            ) = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )

            @dataclass(kw_only=True)
            class Detail:
                service_delivery_error_condition_element: (
                    ServiceDeliveryErrorConditionElement | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "ServiceDeliveryErrorConditionElement",
                        "type": "Element",
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                )
                any_element: list[object] = field(
                    default_factory=list,
                    metadata={
                        "type": "Wildcard",
                        "namespace": "##any",
                    },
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
