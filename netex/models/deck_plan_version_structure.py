from __future__ import annotations

from dataclasses import dataclass, field

from .deck_levels_rel_structure import DeckLevelsRelStructure
from .decks_rel_structure import DecksRelStructure
from .entity_in_version_structure import (
    DataManagedObjectStructure,
    ValidityConditionsRelStructure,
)
from .multilingual_string import MultilingualString
from .vehicle_orientation_enumeration import VehicleOrientationEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckPlanVersionStructure(DataManagedObjectStructure):
    """
    Type for a DECK PLAN.

    Attributes:
        name: Name of DECK PLAN.
        description: Description of DECK PLAN.
        orientation: Description of DECK PLAN.
        configuration_conditions: VALIDITY CONDITIONs used to configure
            DECK PLAN
        deck_levels: DECK LEVELs in DECK PLAN.
        decks: DECKs in DECK PLAN.
    """

    class Meta:
        name = "DeckPlan_VersionStructure"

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
    orientation: VehicleOrientationEnumeration | None = field(
        default=None,
        metadata={
            "name": "Orientation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    configuration_conditions: ValidityConditionsRelStructure | None = field(
        default=None,
        metadata={
            "name": "configurationConditions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    deck_levels: DeckLevelsRelStructure | None = field(
        default=None,
        metadata={
            "name": "deckLevels",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    decks: DecksRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
