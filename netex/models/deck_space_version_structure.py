from __future__ import annotations

from dataclasses import dataclass, field

from .covered_enumeration import CoveredEnumeration
from .deck_component_version_structure import DeckComponentVersionStructure
from .deck_entrance_couples_rel_structure import (
    DeckEntranceCouplesRelStructure,
)
from .deck_entrance_usages_rel_structure import DeckEntranceUsagesRelStructure
from .deck_entrances_rel_structure import DeckEntrancesRelStructure
from .deck_space_capacities_rel_structure import (
    DeckSpaceCapacitiesRelStructure,
)
from .deck_space_ref_structure import DeckSpaceRefStructure
from .deck_windows_rel_structure import DeckWindowsRelStructure
from .type_of_deck_space_ref import TypeOfDeckSpaceRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckSpaceVersionStructure(DeckComponentVersionStructure):
    """
    Type for a DECK SPACE.

    Attributes:
        covered: Whether DECK SPACE is indoors, outdoors, or covered.
            Default is indoors.
        air_conditioned: Whether DECK SPACE is airconditioned.
        smoking_allowed: Whether smoking is allowed in DECK SPACE.
            Default is false.
        type_of_deck_space_ref:
        parent_deck_space_ref: Deck space containing this deck space
        deck_entrances: DECK ENTRANCEs to DECK SPACE.
        deck_entrance_couples: DECK ENTRANCE COUPLEs for DECK SPACE.
        deck_entrance_usages: DECK ENTRANCE USAGEs for DECK SPACE.
        deck_windows: DECK WINDOWs on DECK SPACE.
        total_capacity: The total capacity of people for the DECK SPACE.
        deck_space_capacities: Capacities of DECK SPACE.
    """

    class Meta:
        name = "DeckSpace_VersionStructure"

    covered: CoveredEnumeration | None = field(
        default=None,
        metadata={
            "name": "Covered",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    air_conditioned: bool | None = field(
        default=None,
        metadata={
            "name": "AirConditioned",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    smoking_allowed: bool | None = field(
        default=None,
        metadata={
            "name": "SmokingAllowed",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    type_of_deck_space_ref: TypeOfDeckSpaceRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfDeckSpaceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    parent_deck_space_ref: DeckSpaceRefStructure | None = field(
        default=None,
        metadata={
            "name": "ParentDeckSpaceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_entrances: DeckEntrancesRelStructure | None = field(
        default=None,
        metadata={
            "name": "deckEntrances",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_entrance_couples: DeckEntranceCouplesRelStructure | None = field(
        default=None,
        metadata={
            "name": "deckEntranceCouples",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_entrance_usages: DeckEntranceUsagesRelStructure | None = field(
        default=None,
        metadata={
            "name": "deckEntranceUsages",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_windows: DeckWindowsRelStructure | None = field(
        default=None,
        metadata={
            "name": "deckWindows",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    total_capacity: int | None = field(
        default=None,
        metadata={
            "name": "TotalCapacity",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_space_capacities: DeckSpaceCapacitiesRelStructure | None = field(
        default=None,
        metadata={
            "name": "deckSpaceCapacities",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
