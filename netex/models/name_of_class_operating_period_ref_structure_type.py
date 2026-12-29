from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassOperatingPeriodRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    OperatingPeriod.
    """

    OPERATING_PERIOD = "OperatingPeriod"
    UIC_OPERATING_PERIOD = "UicOperatingPeriod"
