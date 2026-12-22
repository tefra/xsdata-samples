from __future__ import annotations

from dataclasses import dataclass, field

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

    :ivar all_modes: All known modes for stop.
    :ivar mode: Mode affected by SITUATION.
    """

    all_modes: EmptyType | None = field(
        default=None,
        metadata={
            "name": "AllModes",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    mode: list[AffectedModesStructure.Mode] = field(
        default_factory=list,
        metadata={
            "name": "Mode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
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
        air_submode: AirSubmode | None = field(
            default=None,
            metadata={
                "name": "AirSubmode",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        bus_submode: BusSubmode | None = field(
            default=None,
            metadata={
                "name": "BusSubmode",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        coach_submode: CoachSubmode | None = field(
            default=None,
            metadata={
                "name": "CoachSubmode",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        metro_submode: MetroSubmode | None = field(
            default=None,
            metadata={
                "name": "MetroSubmode",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        rail_submode: RailSubmode | None = field(
            default=None,
            metadata={
                "name": "RailSubmode",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        tram_submode: TramSubmode | None = field(
            default=None,
            metadata={
                "name": "TramSubmode",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        water_submode: WaterSubmode | None = field(
            default=None,
            metadata={
                "name": "WaterSubmode",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        telecabin_submode: TelecabinSubmode | None = field(
            default=None,
            metadata={
                "name": "TelecabinSubmode",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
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
