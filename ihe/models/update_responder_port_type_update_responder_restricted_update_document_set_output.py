from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

from ihe.models.registry_response import RegistryResponse

__NAMESPACE__ = "urn:ihe:iti:xds-b:2007"


@dataclass(kw_only=True)
class UpdateResponderPortTypeUpdateResponderRestrictedUpdateDocumentSetOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: (
        UpdateResponderPortTypeUpdateResponderRestrictedUpdateDocumentSetOutput.Header
        | None
    ) = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: UpdateResponderPortTypeUpdateResponderRestrictedUpdateDocumentSetOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        registry_response: RegistryResponse | None = field(
            default=None,
            metadata={
                "name": "RegistryResponse",
                "type": "Element",
                "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0",
            },
        )
        fault: (
            UpdateResponderPortTypeUpdateResponderRestrictedUpdateDocumentSetOutput.Body.Fault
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
            detail: object | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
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
