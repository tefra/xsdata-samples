from __future__ import annotations

from dataclasses import dataclass, field

from .fare_demand_type_enumeration import FareDemandTypeEnumeration
from .quality_structure_factor_version_structure import (
    QualityStructureFactorVersionStructure,
)
from .start_time_at_stop_points_rel_structure import (
    StartTimeAtStopPointsRelStructure,
)
from .stop_use_constraint_enumeration import StopUseConstraintEnumeration
from .time_demand_type_ref import TimeDemandTypeRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareDemandFactorVersionStructure(QualityStructureFactorVersionStructure):
    """
    Type for FARE DEMAND FACTOR.

    Attributes:
        fare_demand_type: Classification of demand using standard
            allowed values.
        time_demand_type_ref:
        stop_use_constraint: Nature of constraint on uses of stop
        start_times_at_stop_points: Start times at SCHEDULED STOP POINTS
            refining FARE DEMAND FACTOR.
    """

    class Meta:
        name = "FareDemandFactor_VersionStructure"

    fare_demand_type: FareDemandTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "FareDemandType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    time_demand_type_ref: TimeDemandTypeRef | None = field(
        default=None,
        metadata={
            "name": "TimeDemandTypeRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    stop_use_constraint: StopUseConstraintEnumeration | None = field(
        default=None,
        metadata={
            "name": "StopUseConstraint",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    start_times_at_stop_points: StartTimeAtStopPointsRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "startTimesAtStopPoints",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
