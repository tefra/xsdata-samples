from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime, XmlDuration

from siri.models.abstract_functional_service_request_structure import (
    AbstractFunctionalServiceRequestStructure,
)
from siri.models.accessibility_needs_filter_structure import (
    AccessibilityNeedsFilterStructure,
)
from siri.models.connection_link_ref import ConnectionLinkRef
from siri.models.extensions_1 import Extensions1
from siri.models.facility_ref import FacilityRef
from siri.models.feature_ref import FeatureRef
from siri.models.framed_vehicle_journey_ref_structure import (
    FramedVehicleJourneyRefStructure,
)
from siri.models.include_translations import IncludeTranslations
from siri.models.interchange_ref import InterchangeRef
from siri.models.line_ref import LineRef
from siri.models.site_ref import SiteRef
from siri.models.stop_place_component_ref_structure import (
    StopPlaceComponentRefStructure,
)
from siri.models.stop_place_ref_structure import StopPlaceRefStructure
from siri.models.stop_point_ref import StopPointRef
from siri.models.vehicle_journey_ref import VehicleJourneyRef
from siri.models.vehicle_ref import VehicleRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityMonitoringRequestStructure(
    AbstractFunctionalServiceRequestStructure
):
    """
    Type for Functional Service Request for Facility Monitoring Service.

    :ivar preview_interval: Forward duration for which Facilities status
        change: only status change which will occur within this time
        span will be returned.
    :ivar start_time: Start time for PreviewInterval. If absent, then
        current time is assumed.
    :ivar facility_ref:
    :ivar feature_ref:
    :ivar line_ref:
    :ivar stop_point_ref:
    :ivar connection_link_ref:
    :ivar framed_vehicle_journey_ref_or_vehicle_journey_ref:
    :ivar interchange_ref:
    :ivar vehicle_ref:
    :ivar stop_place_ref: Reference to a STOP PLACE.
    :ivar stop_place_component_ref: Reference to a STOP PLACE component.
    :ivar site_ref: Reference to a Site.
    :ivar accessibility_needs_filter: Filter only for facility changes
        that affect the following accessibility needs.
    :ivar language: Preferred languages in which to return text values.
    :ivar include_translations:
    :ivar maximum_number_of_facility_conditions: The maximum number of
        facility status in a given delivery. The most recent n Events
        within the look ahead window are included.
    :ivar extensions:
    :ivar version: Version number of request. Fixed
    """

    preview_interval: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "PreviewInterval",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_inclusive": XmlDuration("PT0S"),
        },
    )
    start_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "StartTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_ref: list[FacilityRef] = field(
        default_factory=list,
        metadata={
            "name": "FacilityRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    feature_ref: list[FeatureRef] = field(
        default_factory=list,
        metadata={
            "name": "FeatureRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    line_ref: LineRef | None = field(
        default=None,
        metadata={
            "name": "LineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_point_ref: StopPointRef | None = field(
        default=None,
        metadata={
            "name": "StopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_link_ref: ConnectionLinkRef | None = field(
        default=None,
        metadata={
            "name": "ConnectionLinkRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    framed_vehicle_journey_ref_or_vehicle_journey_ref: (
        FramedVehicleJourneyRefStructure | VehicleJourneyRef | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FramedVehicleJourneyRef",
                    "type": FramedVehicleJourneyRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "VehicleJourneyRef",
                    "type": VehicleJourneyRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    interchange_ref: InterchangeRef | None = field(
        default=None,
        metadata={
            "name": "InterchangeRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_ref: VehicleRef | None = field(
        default=None,
        metadata={
            "name": "VehicleRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_place_ref: StopPlaceRefStructure | None = field(
        default=None,
        metadata={
            "name": "StopPlaceRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_place_component_ref: StopPlaceComponentRefStructure | None = field(
        default=None,
        metadata={
            "name": "StopPlaceComponentRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    site_ref: SiteRef | None = field(
        default=None,
        metadata={
            "name": "SiteRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    accessibility_needs_filter: list[AccessibilityNeedsFilterStructure] = (
        field(
            default_factory=list,
            metadata={
                "name": "AccessibilityNeedsFilter",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    language: list[str] = field(
        default_factory=list,
        metadata={
            "name": "Language",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "en",
        },
    )
    include_translations: IncludeTranslations | None = field(
        default=None,
        metadata={
            "name": "IncludeTranslations",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    maximum_number_of_facility_conditions: int | None = field(
        default=None,
        metadata={
            "name": "MaximumNumberOfFacilityConditions",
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
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )
