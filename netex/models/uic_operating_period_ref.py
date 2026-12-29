from __future__ import annotations

from dataclasses import dataclass

from .operating_period_ref_structure import OperatingPeriodRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UicOperatingPeriodRef(OperatingPeriodRefStructure):
    """
    Reference to an UIC OPERATING PERIOD.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
