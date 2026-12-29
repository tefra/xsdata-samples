from __future__ import annotations

from dataclasses import dataclass, field

from .step_limit_unit_enumeration import StepLimitUnitEnumeration
from .usage_parameter_version_structure import UsageParameterVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StepLimitVersionStructure(UsageParameterVersionStructure):
    """
    Type for STEP LIMIT.

    Attributes:
        restricted: Whether restricted to a number of stops.
        adjustment_units: Units in which steps are counted.
        minimum_number_of_steps: Minimum number of steps allowed.
        maximum_number_of_steps: Maximum number of steps allowed.
        maximum_number_of_trips: Maximum number of Overall trips
            allowed.
    """

    class Meta:
        name = "StepLimit_VersionStructure"

    restricted: bool | None = field(
        default=None,
        metadata={
            "name": "Restricted",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    adjustment_units: StepLimitUnitEnumeration | None = field(
        default=None,
        metadata={
            "name": "AdjustmentUnits",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_number_of_steps: int | None = field(
        default=None,
        metadata={
            "name": "MinimumNumberOfSteps",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_number_of_steps: int | None = field(
        default=None,
        metadata={
            "name": "MaximumNumberOfSteps",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_number_of_trips: int | None = field(
        default=None,
        metadata={
            "name": "MaximumNumberOfTrips",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
