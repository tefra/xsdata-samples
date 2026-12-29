from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassPoolOfVehiclesRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    PoolOfVehicles.
    """

    POOL_OF_VEHICLES = "PoolOfVehicles"
