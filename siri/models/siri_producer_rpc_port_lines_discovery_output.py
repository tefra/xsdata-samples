from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

from siri.models.error_condition_element import ErrorConditionElement
from siri.models.lines_discovery_answer import LinesDiscoveryAnswer

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortLinesDiscoveryOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: SiriProducerRpcPortLinesDiscoveryOutput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: SiriProducerRpcPortLinesDiscoveryOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        lines_discovery_response: LinesDiscoveryAnswer | None = field(
            default=None,
            metadata={
                "name": "LinesDiscoveryResponse",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            },
        )
        fault: SiriProducerRpcPortLinesDiscoveryOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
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
                SiriProducerRpcPortLinesDiscoveryOutput.Body.Fault.Detail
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
                error_condition_element: ErrorConditionElement | None = field(
                    default=None,
                    metadata={
                        "name": "ErrorConditionElement",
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
