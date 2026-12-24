from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.quqi_in000003_uv01 import QuqiIn000003Uv01

__NAMESPACE__ = "urn:ihe:iti:pdqv3:2007"


@dataclass(kw_only=True)
class PdqsupplierPortTypePdqsupplierQuqiIn000003Uv01ContinueInput:
    class Meta:
        name = "Envelope"
        namespace = "http://www.w3.org/2003/05/soap-envelope"

    header: (
        PdqsupplierPortTypePdqsupplierQuqiIn000003Uv01ContinueInput.Header
        | None
    ) = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: PdqsupplierPortTypePdqsupplierQuqiIn000003Uv01ContinueInput.Body = (
        field(
            metadata={
                "name": "Body",
                "type": "Element",
            }
        )
    )

    @dataclass(kw_only=True)
    class Body:
        quqi_in000003_uv01: QuqiIn000003Uv01 = field(
            metadata={
                "name": "QUQI_IN000003UV01",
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
