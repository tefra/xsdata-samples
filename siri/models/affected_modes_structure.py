from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from siri.models.access_modes_enumeration import AccessModesEnumeration
from siri.models.air_submode import AirSubmode
from siri.models.bus_submode import BusSubmode
from siri.models.coach_submode import CoachSubmode
from siri.models.empty_type import EmptyType
from siri.models.metro_submode import MetroSubmode
from siri.models.rail_submode import RailSubmode
from siri.models.telecabin_submode import TelecabinSubmode
from siri.models.tram_submode import TramSubmode
from siri.models.vehicle_mode import VehicleMode
from siri.models.water_submode import WaterSubmode

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedModesStructure:
    """
    Type for TRANSPORT MODEs affecetd by a SITUATION.
    """

    all_modes_or_mode: list[EmptyType | AffectedModesStructure.Mode] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AllModes",
                    "type": EmptyType,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "Mode",
                    "type": ForwardRef("AffectedModesStructure.Mode"),
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class Mode:
        vehicle_mode: VehicleMode | None = field(
            default=None,
            metadata={
                "name": "VehicleMode",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        choice: (
            AirSubmode
            | BusSubmode
            | CoachSubmode
            | MetroSubmode
            | RailSubmode
            | TramSubmode
            | WaterSubmode
            | TelecabinSubmode
            | None
        ) = field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "AirSubmode",
                        "type": AirSubmode,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "BusSubmode",
                        "type": BusSubmode,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "CoachSubmode",
                        "type": CoachSubmode,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "MetroSubmode",
                        "type": MetroSubmode,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "RailSubmode",
                        "type": RailSubmode,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "TramSubmode",
                        "type": TramSubmode,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "WaterSubmode",
                        "type": WaterSubmode,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "TelecabinSubmode",
                        "type": TelecabinSubmode,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
            },
        )
        access_mode: AccessModesEnumeration | None = field(
            default=None,
            metadata={
                "name": "AccessMode",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
