from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from xsdata.models.datatype import XmlDateTime, XmlDuration

from siri.models.block_ref_structure import BlockRefStructure
from siri.models.branding_ref_structure import BrandingRefStructure
from siri.models.branding_structure import BrandingStructure
from siri.models.compound_train import CompoundTrain
from siri.models.control_action_ref_structure import ControlActionRefStructure
from siri.models.course_of_journey_ref_structure import (
    CourseOfJourneyRefStructure,
)
from siri.models.dated_vehicle_journey_indirect_ref_structure import (
    DatedVehicleJourneyIndirectRefStructure,
)
from siri.models.dated_vehicle_journey_ref_structure import (
    DatedVehicleJourneyRefStructure,
)
from siri.models.destination_ref import DestinationRef
from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.estimated_call import EstimatedCall
from siri.models.extensions_1 import Extensions1
from siri.models.facility_change_element import FacilityChangeElement
from siri.models.facility_condition_element import FacilityConditionElement
from siri.models.first_or_last_journey import FirstOrLastJourney
from siri.models.formation_condition import FormationCondition
from siri.models.framed_vehicle_journey_ref_structure import (
    FramedVehicleJourneyRefStructure,
)
from siri.models.group_of_lines_ref_structure import GroupOfLinesRefStructure
from siri.models.journey_note import JourneyNote
from siri.models.journey_part_info_structure import JourneyPartInfoStructure
from siri.models.journey_pattern_ref_structure import (
    JourneyPatternRefStructure,
)
from siri.models.journey_relations_structure import JourneyRelationsStructure
from siri.models.line_ref_structure import LineRefStructure
from siri.models.location_structure import LocationStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.occupancy import Occupancy
from siri.models.operator_ref_structure import OperatorRefStructure
from siri.models.origin_ref import OriginRef
from siri.models.prediction_inaccurate import PredictionInaccurate
from siri.models.prediction_inaccurate_reason import PredictionInaccurateReason
from siri.models.product_category_ref_structure import (
    ProductCategoryRefStructure,
)
from siri.models.progress_rate_enumeration import ProgressRateEnumeration
from siri.models.published_line_name import PublishedLineName
from siri.models.quality_index_enumeration import QualityIndexEnumeration
from siri.models.recorded_call import RecordedCall
from siri.models.route_ref_structure import RouteRefStructure
from siri.models.service_feature_ref import ServiceFeatureRef
from siri.models.simple_contact_structure import SimpleContactStructure
from siri.models.situation_ref import SituationRef
from siri.models.train import Train
from siri.models.train_block_part_structure import TrainBlockPartStructure
from siri.models.train_element import TrainElement
from siri.models.train_element_ref import TrainElementRef
from siri.models.train_number_ref_structure import TrainNumberRefStructure
from siri.models.vehicle_feature_ref_structure import (
    VehicleFeatureRefStructure,
)
from siri.models.vehicle_journey_ref import VehicleJourneyRef
from siri.models.vehicle_modes_of_transport_enumeration import (
    VehicleModesOfTransportEnumeration,
)
from siri.models.vehicle_ref import VehicleRef
from siri.models.vehicle_status_enumeration import VehicleStatusEnumeration
from siri.models.via_name_structure import ViaNameStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedVehicleJourneyStructure:
    """
    Type for Real-time info about a VEHICLE JOURNEY.

    :ivar recorded_at_time: Time at which data of individual journey was
        recorded if different from that of frame. (since SIRI 2.0)
    :ivar line_ref: Reference to a LINE.
    :ivar direction_ref: Reference to a LINE DIRECTION DIRECTION,
        typically outward or return.
    :ivar choice:
    :ivar extra_journey_or_cancellation:
    :ivar journey_pattern_ref: Identifier of JOURNEY PATTERN that
        journey follows.
    :ivar journey_pattern_name: Name of Journey Pattern
    :ivar vehicle_mode: A means of transportation such as bus, rail,
        etc.
    :ivar route_ref: Identifier of ROUTE that journey follows.
    :ivar published_line_name: Name or Number by which the LINE is known
        to the public. (Unbounded since SIRI 2.0)
    :ivar group_of_lines_ref: Reference to a GROUP OF LINEs to which
        journey belongs. SIRI 2.0
    :ivar direction_name: Description of the DIRECTION. May correspond
        to a DESTINATION DISPLAY. (Unbounded since SIRI 2.0)
    :ivar external_line_ref: Alternative identifier of LINE that an
        external system may associate with journey.
    :ivar branding_ref_or_branding:
    :ivar origin_ref:
    :ivar origin_name: Name of the origin of the journey. (Unbounded
        since SIRI 2.0)
    :ivar origin_short_name: Short name of the origin of the journey;
        used to help identify the VEHICLE JOURNEY on arrival boards. If
        absent, same as Origin Name.
    :ivar destination_display_at_origin: DIRECTION name shown for
        journey at the origin. (since SIRI 2.0)
    :ivar via: Names of VIA points, used to help identify the LINE, for
        example, Luton to Luton via Sutton. Currently 3 in VDV. Should
        only be included if the detail level was requested.
    :ivar destination_ref: Reference to a DESTINATION.
    :ivar destination_name: Description of the destination stop (vehicle
        signage), Can be overwritten for a journey, and then also
        section by section by the entry in an individual CALL.
        (Unbounded since SIRI 2.0)
    :ivar destination_short_name: Short name of the DESTINATION.of the
        journey; used to help identify the VEHICLE JOURNEY on arrival
        boards. If absent, same as DestinationName. (Unbounded since
        SIRI 2.0)
    :ivar origin_display_at_destination: Origin name shown for jourey at
        the destination (since SIRI 2.0)
    :ivar operator_ref: OPERATOR of a VEHICLE JOURNEY. Note that the
        operator may change over the course of a journey. This should
        show the operator for the current point in the journey. Use
        Journey Parts tp record all the operators in the whole journeyh.
    :ivar product_category_ref: Product Classification of VEHICLE
        JOURNEY- subdivides a transport mode. e.g. express, local.
    :ivar service_feature_ref: Classification of service into arbitrary
        Service categories, e.g. school bus. Recommended SIRI values
        based on TPEG are given in SIRI documentation and enumerated in
        the siri_facilities package. Corresponds to NeTEX TYPE OF
        SERVICE.
    :ivar vehicle_feature_ref: Features of VEHICLE providing journey.
        Recommended SIRI values based on TPEG are given in SIRI
        documentation and enumerated in the siri_facilities package.
    :ivar vehicle_journey_name: For train services with named journeys.
        Train name, e.g. “West Coast Express”. If omitted: No train
        name. Inherited property. (Unbounded since SIRI 2.0)
    :ivar journey_note:
    :ivar public_contact: Contact details for use by members of public.
        (since SIRI 2.0)
    :ivar operations_contact: Contact details for use by operational
        staff. (since SIRI 2.0)
    :ivar is_dead_run: Allows to flag if the VehicleJourney is a dead
        run. It helps notify to passenger information systems,
        especially if they do not leverage dead runs and/or have a
        different process for them. +v2.3
    :ivar headway_service: Whether this is a Headway Service, that is
        shown as operating at a prescribed interval rather than to a
        fixed timetable. Default is 'false'.
    :ivar origin_aimed_departure_time: Timetabled departure time from
        Origin.
    :ivar destination_aimed_arrival_time: Timetabled arrival time at
        Destination.
    :ivar first_or_last_journey:
    :ivar formation_condition: Information about a change of the
        formation (e.g. TRAIN composition) or changes of vehicles within
        the formation. (since SIRI 2.1)
    :ivar facility_condition_element: Information about a change of
        Equipment availability at stop or on vehicle that may affect
        access or use.
    :ivar facility_change_element:
    :ivar situation_ref:
    :ivar control_action_ref: Reference to a ControlAction having
        possible consequences on the EstimatedVehicleJourney. Note that
        if the ControlAction is the master ControlAction of a
        GroupOfControlActions it is assumed that the reference is valid
        for all the ControlActions of the group.
    :ivar monitored: Whether there is real-time information available
        for journey. Default is 'true'. It is recommended to specify a
        MonitoringError if Monitored is set to 'false'.
    :ivar monitoring_error: If Monitored is 'false', a (list of)
        reason(s) for non-availability of real-time data. Examples are
        "GPS", "GPRS", "Radio" etc. MonitoringError must not be used if
        Monitored is omitted or set to 'true'.
    :ivar in_congestion: Whether the VEHICLE iis in traffic congestion.
        If not, present, not known.
    :ivar in_panic: Whether the panic alarm on the VEHICLE is activated.
        This may lead to indeterminate predictions. If absent, default
        is 'false'.
    :ivar prediction_inaccurate:
    :ivar prediction_inaccurate_reason:
    :ivar data_source: System originating real-time data. Can be used to
        make judgements of relative quality and accuracy compared to
        other feeds.
    :ivar confidence_level: Confidence QUALITY LEVEL of data. Default is
        'reliable'.
    :ivar vehicle_location: Current geospatial location of VEHICLE.
        Measured to front of vehicle.
    :ivar location_recorded_at_time: Time at which location was
        recorded. If not present assume that the recorded at time on the
        containing delivery.
    :ivar bearing: Bearing in compass degrees in which VEHICLE is
        heading.
    :ivar progress_rate: Rate of progress of VEHICLE. Default is
        'normal'
    :ivar velocity: Velocity of VEHICLE. Either actual speed or average
        speed may be used. (since SIRI 2.0)
    :ivar engine_on: Whether the engine of the vehicle is on. Default is
        'true' (since SIRI 2.0)
    :ivar occupancy:
    :ivar delay: Delay of VEHICLE against schedule, to a precision in
        seconds. Early times are shown as negative values.
    :ivar progress_status: An arbitrary textual status description of
        the running of this VEHICLE JOURNEY. (Unbounded 0:* since SIRI
        2.0)
    :ivar vehicle_status: An classification of the progress state of
        running of this VEHICLE JOURNEY. (since SIRI 2.0)
    :ivar train_block_part: If a VEHICLE JOURNEY is a coupled journey,
        i.e. comprises several coupled BLOCKparts, there will be a
        separate delivery for each BLOCKp art and this element will
        indicate the vehicles that the journey part uses.
    :ivar block_ref: BLOCK that VEHICLE is running.
    :ivar course_of_journey_ref: COURSE OF JOURNEY ('Run') that VEHICLE
        is running.
    :ivar vehicle_journey_ref:
    :ivar vehicle_ref:
    :ivar additional_vehicle_journey_ref: Refercence to other VEHICLE
        Journeys (since SIRI 2.0)
    :ivar driver_ref: A reference to the DRIVER or Crew currently logged
        in to operate a monitored VEHICLE. May be omitted if real-time
        data is not available - i.e. it is timetabled data. (since SIRI
        2.0)
    :ivar driver_name: The name oo the Driver or Crew (since SIRI 2.0)
    :ivar train_numbers: TRAIN NUMBERs for journey. (since SIRI 2.0)
    :ivar journey_parts: JOURNEY PARTs making up JOURNEY +SIRIv2.0 e.
    :ivar train_elements:
    :ivar trains:
    :ivar compound_trains:
    :ivar recorded_calls: Complete sequence of stops already visited
        along the route path, in calling order. Only used if observed
        stop data is being recorded. (SIRI 2.0)
    :ivar estimated_calls: Complete sequence of stops along the route
        path, in calling order. Normally this is only the onwards stops
        from the vehicle's current position.
    :ivar is_complete_stop_sequence: Whether the above call sequence is
        complete, i.e. represents every CALL of the SERVICE PATTERN and
        so can be used to replace a previous call sequence. Default is
        'false'.
    :ivar journey_relations: Relations of the journey with other
        journeys, e.g., in case a joining/splitting takes place or the
        journey substitutes for another one etc.
    :ivar extensions:
    """

    recorded_at_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "RecordedAtTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    line_ref: LineRefStructure = field(
        metadata={
            "name": "LineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    direction_ref: DirectionRefStructure = field(
        metadata={
            "name": "DirectionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    choice: list[
        FramedVehicleJourneyRefStructure
        | DatedVehicleJourneyRefStructure
        | DatedVehicleJourneyIndirectRefStructure
        | str
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FramedVehicleJourneyRef",
                    "type": FramedVehicleJourneyRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "DatedVehicleJourneyRef",
                    "type": DatedVehicleJourneyRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "DatedVehicleJourneyIndirectRef",
                    "type": DatedVehicleJourneyIndirectRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "EstimatedVehicleJourneyCode",
                    "type": str,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
            "max_occurs": 2,
        },
    )
    extra_journey_or_cancellation: (
        EstimatedVehicleJourneyStructure.ExtraJourney
        | EstimatedVehicleJourneyStructure.Cancellation
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ExtraJourney",
                    "type": ForwardRef(
                        "EstimatedVehicleJourneyStructure.ExtraJourney"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "Cancellation",
                    "type": ForwardRef(
                        "EstimatedVehicleJourneyStructure.Cancellation"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    journey_pattern_ref: JourneyPatternRefStructure | None = field(
        default=None,
        metadata={
            "name": "JourneyPatternRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    journey_pattern_name: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "JourneyPatternName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_mode: list[VehicleModesOfTransportEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "VehicleMode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    route_ref: RouteRefStructure | None = field(
        default=None,
        metadata={
            "name": "RouteRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    published_line_name: list[PublishedLineName] = field(
        default_factory=list,
        metadata={
            "name": "PublishedLineName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    group_of_lines_ref: GroupOfLinesRefStructure | None = field(
        default=None,
        metadata={
            "name": "GroupOfLinesRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    direction_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "DirectionName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    external_line_ref: LineRefStructure | None = field(
        default=None,
        metadata={
            "name": "ExternalLineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    branding_ref_or_branding: (
        BrandingRefStructure | BrandingStructure | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "BrandingRef",
                    "type": BrandingRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "Branding",
                    "type": BrandingStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    origin_ref: OriginRef | None = field(
        default=None,
        metadata={
            "name": "OriginRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    origin_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "OriginName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    origin_short_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "OriginShortName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    destination_display_at_origin: list[NaturalLanguageStringStructure] = (
        field(
            default_factory=list,
            metadata={
                "name": "DestinationDisplayAtOrigin",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    via: list[ViaNameStructure] = field(
        default_factory=list,
        metadata={
            "name": "Via",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    destination_ref: DestinationRef | None = field(
        default=None,
        metadata={
            "name": "DestinationRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    destination_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "DestinationName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    destination_short_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "DestinationShortName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    origin_display_at_destination: list[NaturalLanguageStringStructure] = (
        field(
            default_factory=list,
            metadata={
                "name": "OriginDisplayAtDestination",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    operator_ref: OperatorRefStructure | None = field(
        default=None,
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    product_category_ref: ProductCategoryRefStructure | None = field(
        default=None,
        metadata={
            "name": "ProductCategoryRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    service_feature_ref: list[ServiceFeatureRef] = field(
        default_factory=list,
        metadata={
            "name": "ServiceFeatureRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_feature_ref: list[VehicleFeatureRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "VehicleFeatureRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_journey_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "VehicleJourneyName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    journey_note: list[JourneyNote] = field(
        default_factory=list,
        metadata={
            "name": "JourneyNote",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    public_contact: SimpleContactStructure | None = field(
        default=None,
        metadata={
            "name": "PublicContact",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    operations_contact: SimpleContactStructure | None = field(
        default=None,
        metadata={
            "name": "OperationsContact",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    is_dead_run: bool | None = field(
        default=None,
        metadata={
            "name": "IsDeadRun",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    headway_service: bool | None = field(
        default=None,
        metadata={
            "name": "HeadwayService",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    origin_aimed_departure_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "OriginAimedDepartureTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    destination_aimed_arrival_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "DestinationAimedArrivalTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    first_or_last_journey: FirstOrLastJourney | None = field(
        default=None,
        metadata={
            "name": "FirstOrLastJourney",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    formation_condition: list[FormationCondition] = field(
        default_factory=list,
        metadata={
            "name": "FormationCondition",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_condition_element: list[FacilityConditionElement] = field(
        default_factory=list,
        metadata={
            "name": "FacilityConditionElement",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_change_element: FacilityChangeElement | None = field(
        default=None,
        metadata={
            "name": "FacilityChangeElement",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_ref: list[SituationRef] = field(
        default_factory=list,
        metadata={
            "name": "SituationRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    control_action_ref: ControlActionRefStructure | None = field(
        default=None,
        metadata={
            "name": "ControlActionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    monitored: bool | None = field(
        default=None,
        metadata={
            "name": "Monitored",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    monitoring_error: list[str] = field(
        default_factory=list,
        metadata={
            "name": "MonitoringError",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "tokens": True,
        },
    )
    in_congestion: bool | None = field(
        default=None,
        metadata={
            "name": "InCongestion",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    in_panic: bool | None = field(
        default=None,
        metadata={
            "name": "InPanic",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    prediction_inaccurate: PredictionInaccurate | None = field(
        default=None,
        metadata={
            "name": "PredictionInaccurate",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    prediction_inaccurate_reason: PredictionInaccurateReason | None = field(
        default=None,
        metadata={
            "name": "PredictionInaccurateReason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    data_source: str | None = field(
        default=None,
        metadata={
            "name": "DataSource",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    confidence_level: QualityIndexEnumeration | None = field(
        default=None,
        metadata={
            "name": "ConfidenceLevel",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "reliable",
        },
    )
    vehicle_location: LocationStructure | None = field(
        default=None,
        metadata={
            "name": "VehicleLocation",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    location_recorded_at_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "LocationRecordedAtTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    bearing: float | None = field(
        default=None,
        metadata={
            "name": "Bearing",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    progress_rate: ProgressRateEnumeration | None = field(
        default=None,
        metadata={
            "name": "ProgressRate",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    velocity: int | None = field(
        default=None,
        metadata={
            "name": "Velocity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    engine_on: bool | None = field(
        default=None,
        metadata={
            "name": "EngineOn",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    occupancy: Occupancy | None = field(
        default=None,
        metadata={
            "name": "Occupancy",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    delay: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "Delay",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    progress_status: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "ProgressStatus",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_status: VehicleStatusEnumeration | None = field(
        default=None,
        metadata={
            "name": "VehicleStatus",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    train_block_part: list[TrainBlockPartStructure] = field(
        default_factory=list,
        metadata={
            "name": "TrainBlockPart",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    block_ref: BlockRefStructure | None = field(
        default=None,
        metadata={
            "name": "BlockRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    course_of_journey_ref: CourseOfJourneyRefStructure | None = field(
        default=None,
        metadata={
            "name": "CourseOfJourneyRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_journey_ref: VehicleJourneyRef | None = field(
        default=None,
        metadata={
            "name": "VehicleJourneyRef",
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
    additional_vehicle_journey_ref: list[FramedVehicleJourneyRefStructure] = (
        field(
            default_factory=list,
            metadata={
                "name": "AdditionalVehicleJourneyRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    driver_ref: str | None = field(
        default=None,
        metadata={
            "name": "DriverRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    driver_name: str | None = field(
        default=None,
        metadata={
            "name": "DriverName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    train_numbers: EstimatedVehicleJourneyStructure.TrainNumbers | None = (
        field(
            default=None,
            metadata={
                "name": "TrainNumbers",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    journey_parts: EstimatedVehicleJourneyStructure.JourneyParts | None = (
        field(
            default=None,
            metadata={
                "name": "JourneyParts",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    train_elements: EstimatedVehicleJourneyStructure.TrainElements | None = (
        field(
            default=None,
            metadata={
                "name": "TrainElements",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    trains: EstimatedVehicleJourneyStructure.Trains | None = field(
        default=None,
        metadata={
            "name": "Trains",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    compound_trains: EstimatedVehicleJourneyStructure.CompoundTrains | None = (
        field(
            default=None,
            metadata={
                "name": "CompoundTrains",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    recorded_calls: EstimatedVehicleJourneyStructure.RecordedCalls | None = (
        field(
            default=None,
            metadata={
                "name": "RecordedCalls",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    estimated_calls: EstimatedVehicleJourneyStructure.EstimatedCalls | None = (
        field(
            default=None,
            metadata={
                "name": "EstimatedCalls",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    is_complete_stop_sequence: bool | None = field(
        default=None,
        metadata={
            "name": "IsCompleteStopSequence",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    journey_relations: JourneyRelationsStructure | None = field(
        default=None,
        metadata={
            "name": "JourneyRelations",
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
    class RecordedCalls:
        recorded_call: list[RecordedCall] = field(
            default_factory=list,
            metadata={
                "name": "RecordedCall",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class EstimatedCalls:
        estimated_call: list[EstimatedCall] = field(
            default_factory=list,
            metadata={
                "name": "EstimatedCall",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class TrainNumbers:
        """
        :ivar train_number_ref: TRAIN NUMBER assigned to VEHICLE
            JOURNEY. +SIRI 2.0
        """

        train_number_ref: list[TrainNumberRefStructure] = field(
            default_factory=list,
            metadata={
                "name": "TrainNumberRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class JourneyParts:
        """
        :ivar journey_part_info: Information about Parts of JOURNEY
            (since SIRI 2.0)
        """

        journey_part_info: list[JourneyPartInfoStructure] = field(
            default_factory=list,
            metadata={
                "name": "JourneyPartInfo",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class TrainElements:
        train_element_ref_or_train_element: list[
            TrainElementRef | TrainElement
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "TrainElementRef",
                        "type": TrainElementRef,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "TrainElement",
                        "type": TrainElement,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class Trains:
        train_ref_or_train: list[object | Train] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "TrainRef",
                        "type": object,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "Train",
                        "type": Train,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class CompoundTrains:
        compound_train_ref_or_compound_train: list[object | CompoundTrain] = (
            field(
                default_factory=list,
                metadata={
                    "type": "Elements",
                    "choices": (
                        {
                            "name": "CompoundTrainRef",
                            "type": object,
                            "namespace": "http://www.siri.org.uk/siri",
                        },
                        {
                            "name": "CompoundTrain",
                            "type": CompoundTrain,
                            "namespace": "http://www.siri.org.uk/siri",
                        },
                    ),
                    "min_occurs": 1,
                },
            )
        )

    @dataclass(kw_only=True)
    class ExtraJourney:
        value: bool = field(default=False)

    @dataclass(kw_only=True)
    class Cancellation:
        value: bool = field(default=False)
