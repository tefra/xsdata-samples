from __future__ import annotations

from dataclasses import dataclass, field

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
from .service_journey_ref import ServiceJourneyRef
from .service_journey_version_structure import ServiceJourneyVersionStructure
from .single_journey_ref import SingleJourneyRef
from .special_service_ref import SpecialServiceRef
from .template_service_journey_ref import TemplateServiceJourneyRef
from .uic_operating_period import UicOperatingPeriod
from .vehicle_journey_ref import VehicleJourneyRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DatedServiceJourneyVersionStructure(ServiceJourneyVersionStructure):
    """
    Data type for Planned VEHICLE JOURNEY (Production Timetable Service).

    Attributes:
        choice_1:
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
    """

    class Meta:
        name = "DatedServiceJourney_VersionStructure"

    choice_1: (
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
