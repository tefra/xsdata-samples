from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from .delta import Delta
from .multilingual_string import MultilingualString
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TraceStructure:
    """
    Type for a TYPE OF TRACE.

    Attributes:
        object_ref: Identifier of ENTITY IN VERSION that has been
            created or modified.
        changed_at: Timestamp of when ENTITY IN VERSION was Changed.
        changed_by: Who made change.
        description: Description of change.
        delta:
        id: Identifier of TRACE.
        created: Date TRACE was first created.
    """

    object_ref: VersionOfObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "ObjectRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    changed_at: XmlDateTime = field(
        metadata={
            "name": "ChangedAt",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    changed_by: str | None = field(
        default=None,
        metadata={
            "name": "ChangedBy",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    delta: Delta | None = field(
        default=None,
        metadata={
            "name": "Delta",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    created: XmlDateTime | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
