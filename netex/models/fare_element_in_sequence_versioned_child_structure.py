from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import VersionedChildStructure
from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareElementInSequenceVersionedChildStructure(VersionedChildStructure):
    """
    Type for FARE ELEMENT IN SEQUENCE.

    Attributes:
        name: Name of FARE ELEMENT IN SEQUENCE.
        description: Description of FARE ELEMENT IN SEQUENCE.
        is_first_in_sequence: Whether element is first in sequence.
            Default is false.
        is_last_in_sequence: Whether element is last in sequence.
            Default is false.
        access_number_is_limited: Whether access is limited.
        minimum_access: Minimum number of times use of this element must
            occur in a given trip. =v1.1
        maximum_access: Maximum number of times use of this element may
            occur in a given trip. +v1.1
        access_number: Number of access.
        order: order of element in sequence. -v2.0
    """

    class Meta:
        name = "FareElementInSequence_VersionedChildStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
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
    is_first_in_sequence: bool | None = field(
        default=None,
        metadata={
            "name": "IsFirstInSequence",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    is_last_in_sequence: bool | None = field(
        default=None,
        metadata={
            "name": "IsLastInSequence",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    access_number_is_limited: bool | None = field(
        default=None,
        metadata={
            "name": "AccessNumberIsLimited",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_access: int | None = field(
        default=None,
        metadata={
            "name": "MinimumAccess",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_access: int | None = field(
        default=None,
        metadata={
            "name": "MaximumAccess",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "1",
        },
    )
    access_number: int | None = field(
        default=None,
        metadata={
            "name": "AccessNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
