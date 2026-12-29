from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFileVersion:
    class Meta:
        name = "CT_FileVersion"

    app_name: str | None = field(
        default=None,
        metadata={
            "name": "appName",
            "type": "Attribute",
        },
    )
    last_edited: str | None = field(
        default=None,
        metadata={
            "name": "lastEdited",
            "type": "Attribute",
        },
    )
    lowest_edited: str | None = field(
        default=None,
        metadata={
            "name": "lowestEdited",
            "type": "Attribute",
        },
    )
    rup_build: str | None = field(
        default=None,
        metadata={
            "name": "rupBuild",
            "type": "Attribute",
        },
    )
    code_name: str | None = field(
        default=None,
        metadata={
            "name": "codeName",
            "type": "Attribute",
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        },
    )
