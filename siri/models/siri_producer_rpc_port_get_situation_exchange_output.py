from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.service_delivery_error_condition_element import (
    ServiceDeliveryErrorConditionElement,
)
from siri.models.situation_exchange_answer import SituationExchangeAnswer

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortGetSituationExchangeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SiriProducerRpcPortGetSituationExchangeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        get_situation_exchange_response: SituationExchangeAnswer | None = (
            field(
                default=None,
                metadata={
                    "name": "GetSituationExchangeResponse",
                    "type": "Element",
                    "namespace": "http://wsdl.siri.org.uk",
                },
            )
        )
        fault: (
            SiriProducerRpcPortGetSituationExchangeOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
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
            detail: (
                SiriProducerRpcPortGetSituationExchangeOutput.Body.Fault.Detail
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
