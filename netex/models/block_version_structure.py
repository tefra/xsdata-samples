from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration, XmlTime

from .block_parts_rel_structure import BlockPartsRelStructure
from .compound_train_ref import CompoundTrainRef
from .courses_of_journeys_rel_structure import CoursesOfJourneysRelStructure
from .day_type_refs_rel_structure import DayTypeRefsRelStructure
from .entity_in_version_structure import DataManagedObjectStructure
from .journey_refs_rel_structure import JourneyRefsRelStructure
from .multilingual_string import MultilingualString
from .point_ref_structure import PointRefStructure
from .powered_train_ref import PoweredTrainRef
from .private_code import PrivateCode
from .relief_opportunities_rel_structure import ReliefOpportunitiesRelStructure
from .train_ref import TrainRef
from .unpowered_train_ref import UnpoweredTrainRef
from .vehicle_service_part_ref import VehicleServicePartRef
from .vehicle_type_ref import VehicleTypeRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BlockVersionStructure(DataManagedObjectStructure):
    """
    Type for BLOCK.

    Attributes:
        name: Name of BLOCK.
        description: Description of BLOCK.
        private_code: DEPRECATED - use privateCodes. -v2.0
        preparation_duration: Preparation time before starting BLOCK.
        start_time: Start time of BLOCK. In principle this can be
            derived from the Start time of the first journey and the
            preparation duration but may be stated explicitly as well.
        start_time_day_offset: Day offset of Start time from current
            OPERATING DAY.
        finishing_duration: Time to complete BLOCK.
        end_time: End time of BLOCK. In principle this can be derived
            from the Start time of the last journey and the finishing
            duration but may be stated explicitly as well.
        end_time_day_offset: Day offset of end time from current
            OPERATING DAY.
        day_types: DAY TYPEs for BLOCK.
        vehicle_service_part_ref:
        vehicle_type_ref_or_train_ref:
        start_point_ref: Point at which BLOCK starts Should be a PARKING
            POINT but might be of unknown type.
        end_point_ref: Point at which BLOCK ends Point at which BLOCK
            starts Should be a PARKING POINT but might be of unknown
            type.
        journeys: JOURNEYS making up BLOCK.
        courses_of_journeys: Runs in BLOCK PART.
        block_parts: BLOCK PARTS in BLOCK.
        relief_opportunities: RELIEF OPPORTUNITIES of a BLOCK-
    """

    class Meta:
        name = "Block_VersionStructure"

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
    preparation_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "PreparationDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    start_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "StartTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    start_time_day_offset: int | None = field(
        default=None,
        metadata={
            "name": "StartTimeDayOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    finishing_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "FinishingDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "EndTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_time_day_offset: int | None = field(
        default=None,
        metadata={
            "name": "EndTimeDayOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    day_types: DayTypeRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "dayTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_service_part_ref: VehicleServicePartRef | None = field(
        default=None,
        metadata={
            "name": "VehicleServicePartRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_type_ref_or_train_ref: (
        CompoundTrainRef
        | UnpoweredTrainRef
        | PoweredTrainRef
        | TrainRef
        | VehicleTypeRef
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "CompoundTrainRef",
                    "type": CompoundTrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "UnpoweredTrainRef",
                    "type": UnpoweredTrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PoweredTrainRef",
                    "type": PoweredTrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TrainRef",
                    "type": TrainRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleTypeRef",
                    "type": VehicleTypeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    start_point_ref: PointRefStructure | None = field(
        default=None,
        metadata={
            "name": "StartPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_point_ref: PointRefStructure | None = field(
        default=None,
        metadata={
            "name": "EndPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    journeys: JourneyRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    courses_of_journeys: CoursesOfJourneysRelStructure | None = field(
        default=None,
        metadata={
            "name": "coursesOfJourneys",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    block_parts: BlockPartsRelStructure | None = field(
        default=None,
        metadata={
            "name": "blockParts",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    relief_opportunities: ReliefOpportunitiesRelStructure | None = field(
        default=None,
        metadata={
            "name": "reliefOpportunities",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
