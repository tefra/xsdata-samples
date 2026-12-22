from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.modification_enumeration import ModificationEnumeration
from siri.models.status_enumeration import StatusEnumeration

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class VersionedObjectStructure:
    """
    Abstract Type for a versioned object.
    """

    created: XmlDateTime = field(
        metadata={
            "type": "Attribute",
        }
    )
    last_updated: XmlDateTime = field(
        metadata={
            "name": "lastUpdated",
            "type": "Attribute",
        }
    )
    modification: ModificationEnumeration = field(
        default=ModificationEnumeration.NEW,
        metadata={
            "type": "Attribute",
        },
    )
    version: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    status: StatusEnumeration = field(
        default=StatusEnumeration.ACTIVE,
        metadata={
            "type": "Attribute",
        },
    )
