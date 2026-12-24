from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.prpa_in201305_uv02 import PrpaIn201305Uv02

__NAMESPACE__ = "urn:ihe:iti:xcpd:2009"


@dataclass(kw_only=True)
class RespondingGatewayPortTypeRespondingGatewayPrpaIn201305Uv02Input:
    class Meta:
        name = "Envelope"
        namespace = "http://www.w3.org/2003/05/soap-envelope"

    header: (
        RespondingGatewayPortTypeRespondingGatewayPrpaIn201305Uv02Input.Header
        | None
    ) = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: RespondingGatewayPortTypeRespondingGatewayPrpaIn201305Uv02Input.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        prpa_in201305_uv02: PrpaIn201305Uv02 = field(
            metadata={
                "name": "PRPA_IN201305UV02",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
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
