from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from .name_of_class import NameOfClass

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LinkRefByValueStructure:
    name_of_class: NameOfClass | None = field(
        default=None,
        metadata={
            "name": "nameOfClass",
            "type": "Attribute",
        },
    )
    created: XmlDateTime | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    changed: XmlDateTime | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    version: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    from_point_ref: str = field(
        metadata={
            "name": "fromPointRef",
            "type": "Attribute",
        }
    )
    to_point_ref: str = field(
        metadata={
            "name": "toPointRef",
            "type": "Attribute",
        }
    )
    name_of_point_ref_class: NameOfClass | None = field(
        default=None,
        metadata={
            "name": "nameOfPointRefClass",
            "type": "Attribute",
        },
    )
    type_of_link_ref: str | None = field(
        default=None,
        metadata={
            "name": "typeOfLinkRef",
            "type": "Attribute",
        },
    )
