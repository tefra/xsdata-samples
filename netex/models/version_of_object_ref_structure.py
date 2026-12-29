from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from .modification_enumeration import ModificationEnumeration
from .name_of_class import NameOfClass

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VersionOfObjectRefStructure:
    """
    Type for a versioned reference to a NeTEx Object.

    Attributes:
        value:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
        created: Date reference was first created.
        changed: Date reference was last changed.
        version: Version number of referenced entity.
        modification: Nature of last modification: new, revise, delete,
            unchanged.
        ref: Identifier of referenced entity.
        version_ref: Identifier of version of referenced entity. For use
            when reference is External and a specific version is
            required. Mutually exclusive with version
        uri: Location of the external entity. +v2.0
    """

    value: str = field()
    name_of_ref_class: NameOfClass | None = field(
        default=None,
        metadata={
            "name": "nameOfRefClass",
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
    modification: ModificationEnumeration | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    ref: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version_ref: str | None = field(
        default=None,
        metadata={
            "name": "versionRef",
            "type": "Attribute",
        },
    )
    uri: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
