from __future__ import annotations

from dataclasses import dataclass, field

from .calls_rel_structure import CallsRelStructure
from .dated_special_service_ref import DatedSpecialServiceRef
from .dated_vehicle_journey_ref import DatedVehicleJourneyRef
from .dead_run_ref import DeadRunRef
from .driver_ref import DriverRef
from .external_object_ref_structure import ExternalObjectRefStructure
from .journey_pattern_ref_structure import JourneyPatternRefStructure
from .normal_dated_vehicle_journey_ref import NormalDatedVehicleJourneyRef
from .operating_day_ref import OperatingDayRef
from .operating_day_view import OperatingDayView
from .replaced_journeys_rel_structure import ReplacedJourneysRelStructure
from .service_alteration_enumeration import ServiceAlterationEnumeration
from .service_journey_ref import ServiceJourneyRef
from .single_journey_ref import SingleJourneyRef
from .special_service_ref import SpecialServiceRef
from .target_passing_times_rel_structure import TargetPassingTimesRelStructure
from .template_service_journey_ref import TemplateServiceJourneyRef
from .uic_operating_period import UicOperatingPeriod
from .vehicle_journey_ref import VehicleJourneyRef
from .vehicle_journey_version_structure import VehicleJourneyVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class NormalDatedVehicleJourneyVersionStructure(
    VehicleJourneyVersionStructure
):
    """
    Type for NORMAL DATED VEHICLE JOURNEY.

    Attributes:
        choice:
        replaced_journeys: DATED VEHICLE JOURNEYs for which current
            VEHICLE JOURNEY is an alteration (i.e. change, replacement,
            supplement). +v2.0
        operating_day_ref_or_operating_day_view:
        uic_operating_period: ** DEPRECATED ** not to be used - left
            available only to avoid breaking compatibility with old rail
            datasets -v2.0
        external_dated_vehicle_journey_ref: An alternative code that
            uniquely identifies theDATED VEHICLE JOURNEY. Specifically
            for use in AVMS systems. For VDV compatibility. DEPRECATED.
            -v2.0
        dated_journey_pattern_ref: Reference to a JOURNEY PATTERN.
        driver_ref: **DEPRECATED** not to be used - It is expected that
            the driver's DUTY refers to the DatedJourneyPattern, not the
            other way around! -v2.0
        dated_passing_times: PASSING TIMEs for JOURNEY.
        dated_calls: CALLs for JOURNEY.
        service_alteration_type: Type of Service alteration. Default is
            planned. +v2.0
    """

    class Meta:
        name = "NormalDatedVehicleJourney_VersionStructure"

    choice: (
        SingleJourneyRef
        | NormalDatedVehicleJourneyRef
        | DatedVehicleJourneyRef
        | DatedSpecialServiceRef
        | SpecialServiceRef
        | TemplateServiceJourneyRef
        | ServiceJourneyRef
        | DeadRunRef
        | VehicleJourneyRef
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "SingleJourneyRef",
                    "type": SingleJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "NormalDatedVehicleJourneyRef",
                    "type": NormalDatedVehicleJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DatedVehicleJourneyRef",
                    "type": DatedVehicleJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DatedSpecialServiceRef",
                    "type": DatedSpecialServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "SpecialServiceRef",
                    "type": SpecialServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TemplateServiceJourneyRef",
                    "type": TemplateServiceJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ServiceJourneyRef",
                    "type": ServiceJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DeadRunRef",
                    "type": DeadRunRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleJourneyRef",
                    "type": VehicleJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    replaced_journeys: ReplacedJourneysRelStructure | None = field(
        default=None,
        metadata={
            "name": "replacedJourneys",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    operating_day_ref_or_operating_day_view: (
        OperatingDayRef | OperatingDayView | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "OperatingDayRef",
                    "type": OperatingDayRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OperatingDayView",
                    "type": OperatingDayView,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    uic_operating_period: UicOperatingPeriod | None = field(
        default=None,
        metadata={
            "name": "UicOperatingPeriod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    external_dated_vehicle_journey_ref: ExternalObjectRefStructure | None = (
        field(
            default=None,
            metadata={
                "name": "ExternalDatedVehicleJourneyRef",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    dated_journey_pattern_ref: JourneyPatternRefStructure | None = field(
        default=None,
        metadata={
            "name": "DatedJourneyPatternRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    driver_ref: DriverRef | None = field(
        default=None,
        metadata={
            "name": "DriverRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    dated_passing_times: TargetPassingTimesRelStructure | None = field(
        default=None,
        metadata={
            "name": "datedPassingTimes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    dated_calls: CallsRelStructure | None = field(
        default=None,
        metadata={
            "name": "datedCalls",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    service_alteration_type: ServiceAlterationEnumeration | None = field(
        default=None,
        metadata={
            "name": "ServiceAlterationType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "planned",
        },
    )
