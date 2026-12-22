from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.affected_facility_structure import AffectedFacilityStructure
from siri.models.affected_stop_place_component_structure import (
    AffectedStopPlaceComponentStructure,
)
from siri.models.affected_stop_place_element_structure import (
    AffectedStopPlaceElementStructure,
)
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.navigation_path_ref_structure import (
    NavigationPathRefStructure,
)
from siri.models.stop_place_ref_structure import StopPlaceRefStructure
from siri.models.stop_place_type_enumeration import StopPlaceTypeEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedStopPlaceWithoutLineStructure(AffectedStopPlaceElementStructure):
    """
    Base Type for information about the STOP PLACEs affected by an
    SITUATION.

    :ivar stop_place_ref: Identifier of STOP PLACE affected by
        SITUATION.
    :ivar stop_place_name: Name of STOP PLACE affected by SITUATION.
        +v2.3
    :ivar place_name: Name of PLACE associated with STOP PLACE.
        (Unbounded since SIRI 2.0)
    :ivar stop_place_type: Type of STOP PLACE.
    :ivar affected_facilities: Facilities available for VEHICLE JOURNEY
        (since SIRI 2.0)
    :ivar affected_components: Quays affected by SITUATION.
    :ivar affected_navigation_paths: PathLinks affected by SITUATION.
    """

    stop_place_ref: StopPlaceRefStructure = field(
        metadata={
            "name": "StopPlaceRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    stop_place_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "StopPlaceName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    place_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "PlaceName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_place_type: StopPlaceTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "StopPlaceType",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    affected_facilities: (
        AffectedStopPlaceWithoutLineStructure.AffectedFacilities | None
    ) = field(
        default=None,
        metadata={
            "name": "AffectedFacilities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    affected_components: (
        AffectedStopPlaceWithoutLineStructure.AffectedComponents | None
    ) = field(
        default=None,
        metadata={
            "name": "AffectedComponents",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    affected_navigation_paths: (
        AffectedStopPlaceWithoutLineStructure.AffectedNavigationPaths | None
    ) = field(
        default=None,
        metadata={
            "name": "AffectedNavigationPaths",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

    @dataclass(kw_only=True)
    class AffectedFacilities:
        """
        :ivar affected_facility: Facililitiy available for VEHICLE
            JOURNEY (since SIRI 2.0)
        """

        affected_facility: list[AffectedFacilityStructure] = field(
            default_factory=list,
            metadata={
                "name": "AffectedFacility",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class AffectedComponents:
        """
        :ivar affected_component: Quay affected by SITUATION.
        """

        affected_component: list[AffectedStopPlaceComponentStructure] = field(
            default_factory=list,
            metadata={
                "name": "AffectedComponent",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )

    @dataclass(kw_only=True)
    class AffectedNavigationPaths:
        navigation_path_ref: list[NavigationPathRefStructure] = field(
            default_factory=list,
            metadata={
                "name": "NavigationPathRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )
