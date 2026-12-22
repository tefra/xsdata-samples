from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.gds_exit_queue_req import GdsExitQueueReq

__NAMESPACE__ = "http://www.travelport.com/service/gdsQueue_v52_0"


@dataclass(kw_only=True)
class GdsExitQueueServicePortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: GdsExitQueueServicePortTypeServiceInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: GdsExitQueueServicePortTypeServiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        gds_exit_queue_req: GdsExitQueueReq = field(
            metadata={
                "name": "GdsExitQueueReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/gdsQueue_v52_0",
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
