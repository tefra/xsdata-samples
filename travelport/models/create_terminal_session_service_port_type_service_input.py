from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.create_terminal_session_req import (
    CreateTerminalSessionReq,
)

__NAMESPACE__ = "http://www.travelport.com/service/terminal_v33_0"


@dataclass(kw_only=True)
class CreateTerminalSessionServicePortTypeServiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: CreateTerminalSessionServicePortTypeServiceInput.Header | None = (
        field(
            default=None,
            metadata={
                "name": "Header",
                "type": "Element",
            },
        )
    )
    body: CreateTerminalSessionServicePortTypeServiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        create_terminal_session_req: CreateTerminalSessionReq = field(
            metadata={
                "name": "CreateTerminalSessionReq",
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
