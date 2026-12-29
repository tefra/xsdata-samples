from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .deck_vehicle_entrance_ref import DeckVehicleEntranceRef
from .entity_in_version_structure import VersionedChildStructure
from .entrance_setting_enumeration import EntranceSettingEnumeration
from .entrance_usage_enumeration import EntranceUsageEnumeration
from .locatable_spot_range_ref_structure import LocatableSpotRangeRefStructure
from .multilingual_string import MultilingualString
from .other_deck_entrance_ref import OtherDeckEntranceRef
from .passenger_entrance_ref import PassengerEntranceRef
from .type_of_deck_entrance_usage_ref import TypeOfDeckEntranceUsageRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckEntranceUsageVersionedChildStructure(VersionedChildStructure):
    """
    Type for a DECK ENTRANCE USAGE.

    Attributes:
        name: Name of DECK ENTRANCE USAGE.
        description: Description of DECK ENTRANCE USAGE.
        entrance_usage_type: Nature of usage: entry, exit etc. See
            allowed values. Default is entryAndExit.
        type_of_deck_entrance_usage_ref:
        entrance_setting: Whether door is kept open, shut or locked. See
            allowed values. Default is shut.
        controlled_locking: Whether door is normally locked for safety
            when in motion. Default is true.
        deck_entrance_ref:
        start_spot: Start of range of LOCATABLE SPOTs.
        end_spot: End of range of LOCATABLE SPOTs.
    """

    class Meta:
        name = "DeckEntranceUsage_VersionedChildStructure"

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
    entrance_usage_type: EntranceUsageEnumeration | None = field(
        default=None,
        metadata={
            "name": "EntranceUsageType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "entryAndExit",
        },
    )
    type_of_deck_entrance_usage_ref: TypeOfDeckEntranceUsageRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfDeckEntranceUsageRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    entrance_setting: EntranceSettingEnumeration | None = field(
        default=None,
        metadata={
            "name": "EntranceSetting",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "shut",
        },
    )
    controlled_locking: bool | None = field(
        default=None,
        metadata={
            "name": "ControlledLocking",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    deck_entrance_ref: (
        OtherDeckEntranceRef
        | DeckVehicleEntranceRef
        | PassengerEntranceRef
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "OtherDeckEntranceRef",
                    "type": OtherDeckEntranceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DeckVehicleEntranceRef",
                    "type": DeckVehicleEntranceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PassengerEntranceRef",
                    "type": PassengerEntranceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    start_spot: LocatableSpotRangeRefStructure | None = field(
        default=None,
        metadata={
            "name": "StartSpot",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_spot: Sequence[LocatableSpotRangeRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "EndSpot",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
