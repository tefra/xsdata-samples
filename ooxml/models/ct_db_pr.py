from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDbPr:
    class Meta:
        name = "CT_DbPr"

    connection: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    command: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    server_command: str | None = field(
        default=None,
        metadata={
            "name": "serverCommand",
            "type": "Attribute",
        },
    )
    command_type: int = field(
        default=2,
        metadata={
            "name": "commandType",
            "type": "Attribute",
        },
    )
