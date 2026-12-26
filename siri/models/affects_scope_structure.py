from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.affected_network_structure import AffectedNetworkStructure
from siri.models.affected_operator_structure import AffectedOperatorStructure
from siri.models.affected_place_structure import AffectedPlaceStructure
from siri.models.affected_roads_structure import AffectedRoadsStructure
from siri.models.affected_stop_place_structure import (
    AffectedStopPlaceStructure,
)
from siri.models.affected_stop_point_structure import (
    AffectedStopPointStructure,
)
from siri.models.affected_vehicle_journey_structure import (
    AffectedVehicleJourneyStructure,
)
from siri.models.affected_vehicle_structure import AffectedVehicleStructure
from siri.models.area_of_interest_enum import AreaOfInterestEnum
from siri.models.empty_type import EmptyType
from siri.models.extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectsScopeStructure:
    """
    Type for Location model for scope of SITUATION or effect.

    :ivar area_of_interest: Affected overall Geographic scope.
    :ivar operators: Affected OPERATORs. If absent, taken from context.
        If present, any OPERATORs stated completely replace those from
        context.
    :ivar networks: Networks affected by SITUATION.
    :ivar stop_points: STOP POINTs affected by SITUATION.
    :ivar stop_places: Places other than STOP POINTs affected by
        SITUATION.
    :ivar places: Places other than STOP POINTs affected by SITUATION.
    :ivar vehicle_journeys: Specific journeys affected by SITUATION.
    :ivar vehicles: Specific vehicles affected by SITUATION. (since SIRI
        2.0)
    :ivar roads: Roads affected by.
    :ivar extensions:
    """

    area_of_interest: AreaOfInterestEnum | None = field(
        default=None,
        metadata={
            "name": "AreaOfInterest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    operators: AffectsScopeStructure.Operators | None = field(
        default=None,
        metadata={
            "name": "Operators",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    networks: AffectsScopeStructure.Networks | None = field(
        default=None,
        metadata={
            "name": "Networks",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_points: AffectsScopeStructure.StopPoints | None = field(
        default=None,
        metadata={
            "name": "StopPoints",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_places: AffectsScopeStructure.StopPlaces | None = field(
        default=None,
        metadata={
            "name": "StopPlaces",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    places: AffectsScopeStructure.Places | None = field(
        default=None,
        metadata={
            "name": "Places",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_journeys: AffectsScopeStructure.VehicleJourneys | None = field(
        default=None,
        metadata={
            "name": "VehicleJourneys",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicles: AffectsScopeStructure.Vehicles | None = field(
        default=None,
        metadata={
            "name": "Vehicles",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    roads: AffectedRoadsStructure | None = field(
        default=None,
        metadata={
            "name": "Roads",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class Operators:
        all_operators_or_affected_operator: list[
            EmptyType | AffectedOperatorStructure
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "AllOperators",
                        "type": EmptyType,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "AffectedOperator",
                        "type": AffectedOperatorStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class Networks:
        """
        :ivar affected_network: Networks and Route(s) affected by
            SITUATION.
        """

        affected_network: list[AffectedNetworkStructure] = field(
            default_factory=list,
            metadata={
                "name": "AffectedNetwork",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class StopPoints:
        """
        :ivar affected_stop_point: STOP POINT affected by SITUATION.
        """

        affected_stop_point: list[AffectedStopPointStructure] = field(
            default_factory=list,
            metadata={
                "name": "AffectedStopPoint",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class StopPlaces:
        """
        :ivar affected_stop_place: STOP PLACE affected by SITUATION.
        """

        affected_stop_place: list[AffectedStopPlaceStructure] = field(
            default_factory=list,
            metadata={
                "name": "AffectedStopPlace",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class Places:
        """
        :ivar affected_place: Place affected by SITUATION.
        """

        affected_place: list[AffectedPlaceStructure] = field(
            default_factory=list,
            metadata={
                "name": "AffectedPlace",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class VehicleJourneys:
        """
        :ivar affected_vehicle_journey: Journeys affected by the
            SITUATION.
        """

        affected_vehicle_journey: list[AffectedVehicleJourneyStructure] = (
            field(
                default_factory=list,
                metadata={
                    "name": "AffectedVehicleJourney",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                    "min_occurs": 1,
                },
            )
        )

    @dataclass(kw_only=True)
    class Vehicles:
        """
        :ivar affected_vehicle: Vehicles affected by the SITUATION.
            (since SIRI 2.0)
        """

        affected_vehicle: list[AffectedVehicleStructure] = field(
            default_factory=list,
            metadata={
                "name": "AffectedVehicle",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )
