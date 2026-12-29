from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import DataManagedObjectStructure
from .journey_headways_rel_structure import JourneyHeadwaysRelStructure
from .journey_layovers_rel_structure import JourneyLayoversRelStructure
from .journey_run_times_rel_structure import JourneyRunTimesRelStructure
from .journey_wait_times_rel_structure import JourneyWaitTimesRelStructure
from .multilingual_string import MultilingualString
from .presentation_structure import PresentationStructure
from .private_code import PrivateCode
from .type_of_time_demand_type_ref import TypeOfTimeDemandTypeRef
from .vehicle_type_preferences_rel_structure import (
    VehicleTypePreferencesRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimeDemandTypeVersionStructure(DataManagedObjectStructure):
    """
    Type for TIME DEMAND TYPE.

    Attributes:
        name: Name of TIME DEMAND TYPE.
        description: Description of TIME DEMAND TYPE.
        private_code: DEPRECATED - use privateCodes. -v2.0
        type_of_time_demand_type_ref:
        presentation: The presentation colours to use for this demand
            type.
        run_times: RUN TIMEs for TIME DEMAND TYPE.
        wait_times: WAIT TIMEs for TIME DEMAND TYPE.
        layovers: LAYOVERs for TIME DEMAND TYPE.
        headways: HEADWAYs for TIME DEMAND TYPE.
        vehicle_preferences: VEHICLE PREFERENCEs for TIME DEMAND TYPE.
    """

    class Meta:
        name = "TimeDemandType_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_time_demand_type_ref: TypeOfTimeDemandTypeRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfTimeDemandTypeRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    presentation: PresentationStructure | None = field(
        default=None,
        metadata={
            "name": "Presentation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    run_times: JourneyRunTimesRelStructure | None = field(
        default=None,
        metadata={
            "name": "runTimes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    wait_times: JourneyWaitTimesRelStructure | None = field(
        default=None,
        metadata={
            "name": "waitTimes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    layovers: JourneyLayoversRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    headways: JourneyHeadwaysRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_preferences: VehicleTypePreferencesRelStructure | None = field(
        default=None,
        metadata={
            "name": "vehiclePreferences",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
