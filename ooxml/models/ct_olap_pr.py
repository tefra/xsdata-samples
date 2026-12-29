from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtOlapPr:
    class Meta:
        name = "CT_OlapPr"

    local: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    local_connection: str | None = field(
        default=None,
        metadata={
            "name": "localConnection",
            "type": "Attribute",
        },
    )
    local_refresh: bool = field(
        default=True,
        metadata={
            "name": "localRefresh",
            "type": "Attribute",
        },
    )
    send_locale: bool = field(
        default=False,
        metadata={
            "name": "sendLocale",
            "type": "Attribute",
        },
    )
    row_drill_count: int | None = field(
        default=None,
        metadata={
            "name": "rowDrillCount",
            "type": "Attribute",
        },
    )
    server_fill: bool = field(
        default=True,
        metadata={
            "name": "serverFill",
            "type": "Attribute",
        },
    )
    server_number_format: bool = field(
        default=True,
        metadata={
            "name": "serverNumberFormat",
            "type": "Attribute",
        },
    )
    server_font: bool = field(
        default=True,
        metadata={
            "name": "serverFont",
            "type": "Attribute",
        },
    )
    server_font_color: bool = field(
        default=True,
        metadata={
            "name": "serverFontColor",
            "type": "Attribute",
        },
    )
