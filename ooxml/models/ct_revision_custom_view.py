from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_revision_action import StRevisionAction

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRevisionCustomView:
    class Meta:
        name = "CT_RevisionCustomView"

    guid: str = field(
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        }
    )
    action: StRevisionAction = field(
        metadata={
            "type": "Attribute",
        }
    )
