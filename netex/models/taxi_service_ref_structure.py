from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_taxi_service_ref_structure_type import (
    NameOfClassTaxiServiceRefStructureType,
)
from .vehicle_pooling_service_ref_structure import (
    VehiclePoolingServiceRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TaxiServiceRefStructure(VehiclePoolingServiceRefStructure):
    """
    Type for a reference to an TAXI SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TaxiServiceRefStructure
    """

    name_of_ref_class: NameOfClassTaxiServiceRefStructureType = field(
        default=NameOfClassTaxiServiceRefStructureType.TAXI_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
