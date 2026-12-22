from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.siri_service_answer import SiriServiceAnswer

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortGetSiriServiceOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SiriProducerRpcPortGetSiriServiceOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        get_siri_service_response: SiriServiceAnswer | None = field(
            default=None,
            metadata={
                "name": "GetSiriServiceResponse",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            },
        )
        fault: SiriProducerRpcPortGetSiriServiceOutput.Body.Fault | None = (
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
            faultcode: str = field(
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
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
