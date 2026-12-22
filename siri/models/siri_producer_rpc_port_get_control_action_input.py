from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.control_action_request_2 import ControlActionRequest2

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SiriProducerRpcPortGetControlActionInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: SiriProducerRpcPortGetControlActionInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        get_control_action: ControlActionRequest2 = field(
            metadata={
                "name": "GetControlAction",
                "type": "Element",
                "namespace": "http://wsdl.siri.org.uk",
            }
        )
