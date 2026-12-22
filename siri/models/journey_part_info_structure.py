from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.compound_train_ref import CompoundTrainRef
from siri.models.operator_ref_structure import OperatorRefStructure
from siri.models.stop_point_ref_structure import StopPointRefStructure
from siri.models.train_number_ref_structure import TrainNumberRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class JourneyPartInfoStructure:
    """
    Type for a reference to JOURNEY PART. (since SIRI 2.0).

    :ivar journey_part_ref: Reference to a JOURNEY part. (since SIRI
        2.0)
    :ivar train_number_ref: Train Number for JOURNEY PART (since SIRI
        2.0)
    :ivar operator_ref: OPERATOR of JOURNEY PART. (since SIRI 2.0)
    :ivar compound_train_ref: Reference to COMPOUND TRAIN that
        represents the train formation/composition as a whole (for this
        JOURNEY PART). (since SIRI 2.1) A journey does always have one
        or more JOURNEY PARTs for which the train formation/composition
        remains unchanged.
    :ivar from_stop_point_ref: Reference to the SCHEDULED STOP POINT at
        which the related JOURNEY PART begins.
    :ivar to_stop_point_ref: Reference to the SCHEDULED STOP POINT at
        which the related JOURNEY PART ends.
    :ivar start_time: Time at which the related JOURNEY PART begins.
    :ivar end_time: Time at which the related JOURNEY PART ends.
    """

    journey_part_ref: str | None = field(
        default=None,
        metadata={
            "name": "JourneyPartRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    train_number_ref: TrainNumberRefStructure | None = field(
        default=None,
        metadata={
            "name": "TrainNumberRef",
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
    compound_train_ref: CompoundTrainRef | None = field(
        default=None,
        metadata={
            "name": "CompoundTrainRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    from_stop_point_ref: StopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "FromStopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    to_stop_point_ref: StopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "ToStopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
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
    end_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "EndTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
