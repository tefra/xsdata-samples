from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlTime

from .block_part_ref import BlockPartRef
from .entity_in_version_structure import DataManagedObjectStructure
from .journey_part_couple_ref import JourneyPartCoupleRef
from .journey_part_positions_rel_structure import (
    JourneyPartPositionsRelStructure,
)
from .journey_part_ref_structure import JourneyPartRefStructure
from .multilingual_string import MultilingualString
from .occupancy_view_rel_structure import OccupancyViewRelStructure
from .purpose_of_journey_partition_ref import PurposeOfJourneyPartitionRef
from .scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from .service_facility_sets_rel_structure import (
    ServiceFacilitySetsRelStructure,
)
from .train_block_part_ref import TrainBlockPartRef
from .train_number_ref import TrainNumberRef
from .type_of_product_category_ref import TypeOfProductCategoryRef
from .vehicle_journey_ref_structure import VehicleJourneyRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyPartVersionStructure(DataManagedObjectStructure):
    """
    Type for JOURNEY PART.

    Attributes:
        description: Description of JOURNEY PART.
        parent_journey_ref: Reference to parent of which this is part.
            If given by context does not need to be stated.
        day_offset_relative_to_main_part: OPERATING DAY day offset of
            parent journey relative to OPERATING DAY date of main
            JOURNEY PART journey. Positive value indicates a later
            OPERATING DAY date for parent journey. Does not need to be
            stated if 0 or not relevant for context.
        main_part_ref: Main JOURNEY PART for journey.
        journey_part_couple_ref:
        train_number_ref:
        block_part_ref:
        from_stop_point_ref: Point at which this JOURNEY PART starts.
        to_stop_point_ref: Point at which this JOURNEY PART ends.
        start_time: Start time of JOURNEY PART.
        start_time_day_offset: Number of days after journey start time
            that start time is.
        end_time: End time of JOURNEY PART.
        end_time_day_offset: Number of days after journey start time
            that end time is.
        vehicle_orientation: Orientation of the vehicle carrying out the
            JOURNEY PART compared to the definition of the corresponding
            VEHICLE TYPE. true for forward.
        purpose_of_journey_partition_ref:
        facilities: Facilities available during JOURNEY PART.
        journey_part_positions: Positions in Train of JOURNEY PART.
        occupancies: OCCUPANCYs associated with this journey. +v2.0
        type_of_product_category_ref:
        order: Order of JOURNEY PART within JOURNEY. -v2.0
    """

    class Meta:
        name = "JourneyPart_VersionStructure"

    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    parent_journey_ref: VehicleJourneyRefStructure | None = field(
        default=None,
        metadata={
            "name": "ParentJourneyRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    day_offset_relative_to_main_part: int | None = field(
        default=None,
        metadata={
            "name": "DayOffsetRelativeToMainPart",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    main_part_ref: JourneyPartRefStructure | None = field(
        default=None,
        metadata={
            "name": "MainPartRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    journey_part_couple_ref: JourneyPartCoupleRef | None = field(
        default=None,
        metadata={
            "name": "JourneyPartCoupleRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    train_number_ref: TrainNumberRef | None = field(
        default=None,
        metadata={
            "name": "TrainNumberRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    block_part_ref: TrainBlockPartRef | BlockPartRef | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TrainBlockPartRef",
                    "type": TrainBlockPartRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BlockPartRef",
                    "type": BlockPartRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    from_stop_point_ref: ScheduledStopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "FromStopPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    to_stop_point_ref: ScheduledStopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "ToStopPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    start_time: XmlTime = field(
        metadata={
            "name": "StartTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    start_time_day_offset: int | None = field(
        default=None,
        metadata={
            "name": "StartTimeDayOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "0",
        },
    )
    end_time: XmlTime = field(
        metadata={
            "name": "EndTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    end_time_day_offset: int | None = field(
        default=None,
        metadata={
            "name": "EndTimeDayOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "0",
        },
    )
    vehicle_orientation: bool | None = field(
        default=None,
        metadata={
            "name": "VehicleOrientation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    purpose_of_journey_partition_ref: PurposeOfJourneyPartitionRef | None = (
        field(
            default=None,
            metadata={
                "name": "PurposeOfJourneyPartitionRef",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    facilities: ServiceFacilitySetsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    journey_part_positions: JourneyPartPositionsRelStructure | None = field(
        default=None,
        metadata={
            "name": "journeyPartPositions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    occupancies: OccupancyViewRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_product_category_ref: TypeOfProductCategoryRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfProductCategoryRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
