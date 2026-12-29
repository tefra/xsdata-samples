from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_web_source_type import StWebSourceType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtWebPublishItem:
    class Meta:
        name = "CT_WebPublishItem"

    id: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    div_id: str = field(
        metadata={
            "name": "divId",
            "type": "Attribute",
        }
    )
    source_type: StWebSourceType = field(
        metadata={
            "name": "sourceType",
            "type": "Attribute",
        }
    )
    source_ref: str | None = field(
        default=None,
        metadata={
            "name": "sourceRef",
            "type": "Attribute",
        },
    )
    source_object: str | None = field(
        default=None,
        metadata={
            "name": "sourceObject",
            "type": "Attribute",
        },
    )
    destination_file: str = field(
        metadata={
            "name": "destinationFile",
            "type": "Attribute",
        }
    )
    title: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_republish: bool = field(
        default=False,
        metadata={
            "name": "autoRepublish",
            "type": "Attribute",
        },
    )
