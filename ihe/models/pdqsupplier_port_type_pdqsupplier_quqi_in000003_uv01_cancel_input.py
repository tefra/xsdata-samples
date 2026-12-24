from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.quqi_in000003_uv01_cancel import QuqiIn000003Uv01Cancel

__NAMESPACE__ = "urn:ihe:iti:pdqv3:2007"


@dataclass(kw_only=True)
class PdqsupplierPortTypePdqsupplierQuqiIn000003Uv01CancelInput:
    class Meta:
        name = "Envelope"
        namespace = "http://www.w3.org/2003/05/soap-envelope"

    header: (
        PdqsupplierPortTypePdqsupplierQuqiIn000003Uv01CancelInput.Header | None
    ) = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: PdqsupplierPortTypePdqsupplierQuqiIn000003Uv01CancelInput.Body = (
        field(
            metadata={
                "name": "Body",
                "type": "Element",
            }
        )
    )

    @dataclass(kw_only=True)
    class Body:
        quqi_in000003_uv01_cancel: QuqiIn000003Uv01Cancel = field(
            metadata={
                "name": "QUQI_IN000003UV01_Cancel",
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
