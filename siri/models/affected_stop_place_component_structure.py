from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.accessibility_feature_enumeration_2 import (
    AccessibilityFeatureEnumeration2,
)
from siri.models.affected_facility_structure import AffectedFacilityStructure
from siri.models.affected_stop_place_element_structure import (
    AffectedStopPlaceElementStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.link_projection import LinkProjection
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.offset_structure import OffsetStructure
from siri.models.point_projection import PointProjection
from siri.models.stop_place_component_ref_structure import (
    StopPlaceComponentRefStructure,
)
from siri.models.stop_place_component_type_enumeration import (
    StopPlaceComponentTypeEnumeration,
)
from siri.models.zone_projection import ZoneProjection

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedStopPlaceComponentStructure(AffectedStopPlaceElementStructure):
    """
    Type for information about the quays affected by an SITUATION.

    :ivar component_ref: Reference to a STOP PLACE.
    :ivar component_name: Name of component. (Unbounded since SIRI 2.0)
    :ivar component_type: Type of Component.
    :ivar point_projection:
    :ivar link_projection:
    :ivar zone_projection:
    :ivar offset: Further qualifcation of affected part of Link
        projection,
    :ivar access_feature_type: Type of AccessFeature (+SIRI.20)
    :ivar affected_facilities: Facilities available for component (since
        SIRI 2.0)
    :ivar extensions:
    """

    component_ref: StopPlaceComponentRefStructure = field(
        metadata={
            "name": "ComponentRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    component_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "ComponentName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    component_type: StopPlaceComponentTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "ComponentType",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    point_projection: PointProjection | None = field(
        default=None,
        metadata={
            "name": "PointProjection",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
    link_projection: LinkProjection | None = field(
        default=None,
        metadata={
            "name": "LinkProjection",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
    zone_projection: ZoneProjection | None = field(
        default=None,
        metadata={
            "name": "ZoneProjection",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
    offset: OffsetStructure | None = field(
        default=None,
        metadata={
            "name": "Offset",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    access_feature_type: AccessibilityFeatureEnumeration2 | None = field(
        default=None,
        metadata={
            "name": "AccessFeatureType",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    affected_facilities: (
        AffectedStopPlaceComponentStructure.AffectedFacilities | None
    ) = field(
        default=None,
        metadata={
            "name": "AffectedFacilities",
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
    class AffectedFacilities:
        """
        :ivar affected_facility: Facility available for VEHICLE JOURNEY
            (since SIRI 2.0)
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
