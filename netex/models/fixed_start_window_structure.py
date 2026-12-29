from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FixedStartWindowStructure:
    """
    Type for Fixed Start Window.

    Attributes:
        maximum_services_before: If UsageStartConstraintType is
            "fixedWindow", maximum number of services before the booked
            train that may also be used. +v1.1
        flexible_period_before: If UsageStartConstraintType is
            "fixedWindow", maximum period before the booked train during
            which other trains may also be caught. +v1.1
        maximum_services_after: If UsageStartConstraintType is
            "fixedWindow", maximum number of services after the booked
            train that may also be used. +v1.1
        flexible_period_after: If UsageStartConstraintType is
            "fixedWindow", maximum period after the booked train during
            which other trains may also be caught. +v1.1
    """

    maximum_services_before: int | None = field(
        default=None,
        metadata={
            "name": "MaximumServicesBefore",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    flexible_period_before: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "FlexiblePeriodBefore",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_services_after: int | None = field(
        default=None,
        metadata={
            "name": "MaximumServicesAfter",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    flexible_period_after: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "FlexiblePeriodAfter",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
