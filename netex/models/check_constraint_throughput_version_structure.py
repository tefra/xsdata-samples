from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .assignment_version_structure import AssignmentVersionStructure
from .check_constraint_ref import CheckConstraintRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CheckConstraintThroughputVersionStructure(AssignmentVersionStructure):
    """
    Type for a CHECK CONSTRAINT THROUGHPUT.

    Attributes:
        check_constraint_ref:
        period: Interval for measurement.
        maximum_passengers: Maximum number of passengers.
        average_passengers: Average number of passengers.
        wheelchair_passengers: Maximum number of wheelchair passengers.
    """

    class Meta:
        name = "CheckConstraintThroughput_VersionStructure"

    check_constraint_ref: CheckConstraintRef | None = field(
        default=None,
        metadata={
            "name": "CheckConstraintRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    period: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "Period",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_passengers: int | None = field(
        default=None,
        metadata={
            "name": "MaximumPassengers",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    average_passengers: int | None = field(
        default=None,
        metadata={
            "name": "AveragePassengers",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    wheelchair_passengers: int | None = field(
        default=None,
        metadata={
            "name": "WheelchairPassengers",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
