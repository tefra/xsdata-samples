from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from .delta_values_rel_structure import DeltaValuesRelStructure
from .modification_enumeration import ModificationEnumeration
from .simple_object_ref import SimpleObjectRef
from .simple_object_ref_structure import SimpleObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeltaStructure:
    """
    Type for a DELTA.

    Attributes:
        simple_object_ref:
        from_version_ref: Base version against which DELTA is made.
        to_version_ref: Version being compared against baseline by
            DELTA.
        modification: Nature of change.
        delta_values: Values for changes to ENTITY.
        id: Identifier of DELTA.
        created: Date reference was first created.
    """

    simple_object_ref: SimpleObjectRef | None = field(
        default=None,
        metadata={
            "name": "SimpleObjectRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    from_version_ref: SimpleObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "FromVersionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    to_version_ref: SimpleObjectRefStructure = field(
        metadata={
            "name": "ToVersionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    modification: ModificationEnumeration | None = field(
        default=None,
        metadata={
            "name": "Modification",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "revise",
        },
    )
    delta_values: DeltaValuesRelStructure | None = field(
        default=None,
        metadata={
            "name": "deltaValues",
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
