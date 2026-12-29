from __future__ import annotations

from dataclasses import dataclass, field

from .service_facility_set_version_structure import (
    ServiceFacilitySetVersionStructure,
)
from .train_element_type_type_enumeration import (
    TrainElementTypeTypeEnumeration,
)
from .type_of_rolling_stock_ref import TypeOfRollingStockRef
from .vehicle_version_structure import VehicleVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RollingStockItemVersionStructure(VehicleVersionStructure):
    """
    Type for a ROLLING STOCK ITEM.

    Attributes:
        rolling_stock_type: Fixed classification of ROLLING STOCK ITEM.
        type_of_rolling_stock_ref:
        facilities: Facilities found in ROLLING STOCK ITEM.
    """

    class Meta:
        name = "RollingStockItem_VersionStructure"

    rolling_stock_type: TrainElementTypeTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "RollingStockType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_rolling_stock_ref: TypeOfRollingStockRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfRollingStockRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    facilities: ServiceFacilitySetVersionStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
