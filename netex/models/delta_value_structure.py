from __future__ import annotations

from dataclasses import dataclass, field

from .modification_enumeration import ModificationEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeltaValueStructure:
    """
    Type for a DELTA VALUE.

    Attributes:
        delta_ref: Identifier of DELTA of which this is part.
        modification: Nature of change made by DELTA.
        value_name: Name of VALUE altered by DELTA.
        old_value: Previous value for attribute.
        new_value: New value for attribute set by DELTA.
        id: Identifier of DELTA.
    """

    delta_ref: str | None = field(
        default=None,
        metadata={
            "name": "DeltaRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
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
    value_name: str | None = field(
        default=None,
        metadata={
            "name": "ValueName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    old_value: object | None = field(
        default=None,
        metadata={
            "name": "OldValue",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    new_value: object | None = field(
        default=None,
        metadata={
            "name": "NewValue",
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
