from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .alternative_names_rel_structure import AlternativeNamesRelStructure
from .machine_readable_enumeration import MachineReadableEnumeration
from .media_type_enumeration import MediaTypeEnumeration
from .type_of_entity_version_structure import TypeOfEntityVersionStructure
from .types_of_machine_readabilities_rel_structure import (
    TypesOfMachineReadabilitiesRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfTravelDocumentVersionStructure(TypeOfEntityVersionStructure):
    """
    Type for TYPE OF TRAVEL DOCUMENT.

    Attributes:
        is_card: Whether the MACHINE READABILITY is a card.
        is_smart_card: Whether the MACHINE READABILITY can contain
            applications and or stored value.
        has_photo: Whether the MACHINE READABILITY has a photo.
        media_type: Classification of the MACHINE READABILITY by Media
            Type.
        machine_readable: Classification of the MACHINE READABILITY by
            Machine Readable mechanism.
        types_of_machine_readabilities: Open-ended classification of
            machine readable capabilities compatible with TRAVEL
            DOCUMENT.
        alternative_names: ALTERNATIVE NAMES for MACHINE READABILITY.
    """

    class Meta:
        name = "TypeOfTravelDocument_VersionStructure"

    is_card: bool | None = field(
        default=None,
        metadata={
            "name": "IsCard",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    is_smart_card: bool | None = field(
        default=None,
        metadata={
            "name": "IsSmartCard",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    has_photo: bool | None = field(
        default=None,
        metadata={
            "name": "HasPhoto",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    media_type: MediaTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "MediaType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    machine_readable: Sequence[MachineReadableEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "MachineReadable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    types_of_machine_readabilities: (
        TypesOfMachineReadabilitiesRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "typesOfMachineReadabilities",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    alternative_names: AlternativeNamesRelStructure | None = field(
        default=None,
        metadata={
            "name": "alternativeNames",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
