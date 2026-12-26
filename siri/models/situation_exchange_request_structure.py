from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from xsdata.models.datatype import XmlDateTime, XmlDuration

from siri.models.abstract_functional_service_request_structure import (
    AbstractFunctionalServiceRequestStructure,
)
from siri.models.access_modes_enumeration import AccessModesEnumeration
from siri.models.air_submode import AirSubmode
from siri.models.bus_submode import BusSubmode
from siri.models.coach_submode import CoachSubmode
from siri.models.connection_link_ref import ConnectionLinkRef
from siri.models.country_ref_structure import CountryRefStructure
from siri.models.extensions_1 import Extensions1
from siri.models.facility_ref import FacilityRef
from siri.models.framed_vehicle_journey_ref_structure import (
    FramedVehicleJourneyRefStructure,
)
from siri.models.half_open_timestamp_input_range_structure import (
    HalfOpenTimestampInputRangeStructure,
)
from siri.models.include_translations import IncludeTranslations
from siri.models.information_status_enum import InformationStatusEnum
from siri.models.interchange_ref import InterchangeRef
from siri.models.line_direction_structure import LineDirectionStructure
from siri.models.line_ref import LineRef
from siri.models.location_structure import LocationStructure
from siri.models.metro_submode import MetroSubmode
from siri.models.operational_unit_ref_structure import (
    OperationalUnitRefStructure,
)
from siri.models.operator_ref_structure import OperatorRefStructure
from siri.models.passenger_accessibility_needs_structure import (
    PassengerAccessibilityNeedsStructure,
)
from siri.models.predictability_enumeration import PredictabilityEnumeration
from siri.models.rail_submode import RailSubmode
from siri.models.road_filter_structure import RoadFilterStructure
from siri.models.scope_type_enumeration import ScopeTypeEnumeration
from siri.models.severity_enumeration import SeverityEnumeration
from siri.models.stop_place_ref_structure import StopPlaceRefStructure
from siri.models.stop_place_space_ref_structure import (
    StopPlaceSpaceRefStructure,
)
from siri.models.stop_point_ref import StopPointRef
from siri.models.telecabin_submode import TelecabinSubmode
from siri.models.tram_submode import TramSubmode
from siri.models.vehicle_journey_ref import VehicleJourneyRef
from siri.models.vehicle_mode import VehicleMode
from siri.models.vehicle_ref import VehicleRef
from siri.models.verification_status_enumeration import (
    VerificationStatusEnumeration,
)
from siri.models.water_submode import WaterSubmode
from siri.models.workflow_status_enumeration import WorkflowStatusEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationExchangeRequestStructure(
    AbstractFunctionalServiceRequestStructure
):
    """
    Type for Functional Service Request for Situation Exchange Service.

    :ivar preview_interval: Forward duration for which SITUATIONs should
        be included, that is, only SITUATIONs that start before the end
        of this window time will be included.
    :ivar start_time: Start time for selecting SITUATIONs to be sent.
        Only SITUATIONs or updates created after this time will be sent.
        This enables a restart without resending everything.
    :ivar validity_period: Temporal scope of Situations be included in
        response. The Situations must be valid within the specified
        period of time. (since SIRI 2.0)
    :ivar include_only_if_in_publication_window: Only incidents that are
        currently within their publication window should be included.
        Otherwise all incidents will be included. Default is false
    :ivar vehicle_mode:
    :ivar choice:
    :ivar access_mode:
    :ivar severity: Severity filter value to apply: only SITUATIONs with
        a severity greater than or equal to the specified value will be
        returned. See TPEG severities. Default is 'normal'.
    :ivar scope: Types of SITUATION to include.
    :ivar predictability: Whether just planned, unplanned or both
        SITUATIONs will be returned.
    :ivar keywords: Arbitrary application specific classifiers. Only
        SITUATIONs that match these keywords will be returned.
    :ivar verification: Whether incident has been verified or not If not
        specified return all.
    :ivar progress: Workflow Progress Status. One of a specified set of
        overall processing states assigned to SITUATION. For example,
        'Draft' for not yet published; 'Published' for live SITUATIONs;
        'Closed' indicates a completed SITUATION. If not specified
        return open, published closing and closed. l.
    :ivar reality: Whether SITUATION is real or a test. If not specified
        return all.
    :ivar operator_ref: Reference to an OPERATOR. If unspecified, all
        OPERATOR.s.
    :ivar operational_unit_ref: OPERATIONAL UNIT responsible for
        managing services.
    :ivar network_ref: Reference to a NETWORK.
    :ivar line_ref_or_lines:
    :ivar stop_point_ref:
    :ivar connection_link_ref:
    :ivar facility_ref:
    :ivar stop_place_ref: Reference to a STOP PLACE.
    :ivar stop_place_component_ref: Reference to part of a STOP PLACE.
        (since SIRI 2.0)
    :ivar framed_vehicle_journey_ref_or_vehicle_journey_ref:
    :ivar interchange_ref:
    :ivar vehicle_ref:
    :ivar country_ref: Reference to a COUNTRY where incident takes place
        If specified only incidents that affect this place country will
        be returned.
    :ivar place_ref: Reference to a TOPOGRAPHIC PLACE. Only incidents
        which are deemed to affect this place will be returned.
    :ivar location: Bounding box of an arbitrary area. Only incidents
        geocoded as falling within area will be included.
    :ivar situation_road_filter: Parameters to filter Situation Exchange
        Service requests, based on the SITUATION Road. Logically ANDed
        with other values.
    :ivar accessibility_need_filter: Parameters to filter Situation
        Exchange Service requests, based on specific needs.
    :ivar language: Preferred languages in which to return text values.
    :ivar include_translations:
    :ivar maximum_number_of_situation_elements: The maximum number of
        SITUATION elements to return in a given delivery. The most
        recent n Events within the look ahead window are included.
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
    validity_period: HalfOpenTimestampInputRangeStructure | None = field(
        default=None,
        metadata={
            "name": "ValidityPeriod",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    include_only_if_in_publication_window: bool | None = field(
        default=None,
        metadata={
            "name": "IncludeOnlyIfInPublicationWindow",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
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
    severity: SeverityEnumeration | None = field(
        default=None,
        metadata={
            "name": "Severity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "normal",
        },
    )
    scope: list[ScopeTypeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "Scope",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    predictability: PredictabilityEnumeration | None = field(
        default=None,
        metadata={
            "name": "Predictability",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    keywords: list[str] = field(
        default_factory=list,
        metadata={
            "name": "Keywords",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "tokens": True,
        },
    )
    verification: VerificationStatusEnumeration | None = field(
        default=None,
        metadata={
            "name": "Verification",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    progress: list[WorkflowStatusEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "Progress",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "open",
        },
    )
    reality: InformationStatusEnum | None = field(
        default=None,
        metadata={
            "name": "Reality",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    operator_ref: OperatorRefStructure | None = field(
        default=None,
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    operational_unit_ref: list[OperationalUnitRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "OperationalUnitRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    network_ref: OperatorRefStructure | None = field(
        default=None,
        metadata={
            "name": "NetworkRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    line_ref_or_lines: list[
        LineRef | SituationExchangeRequestStructure.Lines
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "LineRef",
                    "type": LineRef,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "Lines",
                    "type": ForwardRef(
                        "SituationExchangeRequestStructure.Lines"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    stop_point_ref: list[StopPointRef] = field(
        default_factory=list,
        metadata={
            "name": "StopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_link_ref: list[ConnectionLinkRef] = field(
        default_factory=list,
        metadata={
            "name": "ConnectionLinkRef",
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
    stop_place_ref: StopPlaceRefStructure | None = field(
        default=None,
        metadata={
            "name": "StopPlaceRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_place_component_ref: StopPlaceSpaceRefStructure | None = field(
        default=None,
        metadata={
            "name": "StopPlaceComponentRef",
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
    country_ref: CountryRefStructure | None = field(
        default=None,
        metadata={
            "name": "CountryRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    place_ref: str | None = field(
        default=None,
        metadata={
            "name": "PlaceRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    location: list[LocationStructure] = field(
        default_factory=list,
        metadata={
            "name": "Location",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "max_occurs": 2,
        },
    )
    situation_road_filter: (
        SituationExchangeRequestStructure.SituationRoadFilter | None
    ) = field(
        default=None,
        metadata={
            "name": "SituationRoadFilter",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    accessibility_need_filter: list[PassengerAccessibilityNeedsStructure] = (
        field(
            default_factory=list,
            metadata={
                "name": "AccessibilityNeedFilter",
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
    maximum_number_of_situation_elements: int | None = field(
        default=None,
        metadata={
            "name": "MaximumNumberOfSituationElements",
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

    @dataclass(kw_only=True)
    class Lines:
        """
        :ivar line_direction: Filter the results to include only the
            given line. and direction
        """

        line_direction: list[LineDirectionStructure] = field(
            default_factory=list,
            metadata={
                "name": "LineDirection",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class SituationRoadFilter:
        road_filter: list[RoadFilterStructure] = field(
            default_factory=list,
            metadata={
                "name": "RoadFilter",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )
