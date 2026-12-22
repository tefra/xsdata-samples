from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.terminal_req import TerminalReq

__NAMESPACE__ = "http://www.travelport.com/service/terminal_v33_0"


@dataclass(kw_only=True)
class TerminalServicePortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: TerminalServicePortTypeServiceInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: TerminalServicePortTypeServiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        terminal_req: TerminalReq = field(
            metadata={
                "name": "TerminalReq",
                "type": "Element",
                "namespace": "http://www.travelport.com/schema/terminal_v33_0",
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
