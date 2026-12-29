from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from .name_of_class import NameOfClass

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DistanceMatrixElementRefByValueStructure:
    """
    Type for a reference to a LINK. by O/D value.

    Attributes:
        name_of_class: Name of class of LINK.
        created: Date reference was first created.
        changed: Date reference was last changed.
        version: Version number of referenced entity.
        from_ref: Identifier of a POINT. at which LINK starts.
        to_ref: Identifier of a POINT. at which LINK ends.
        name_of_point_ref_class: Class of POINT referenced by LINK.
    """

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
    from_ref: str = field(
        metadata={
            "name": "fromRef",
            "type": "Attribute",
        }
    )
    to_ref: str = field(
        metadata={
            "name": "toRef",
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
