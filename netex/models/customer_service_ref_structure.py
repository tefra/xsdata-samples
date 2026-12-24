from __future__ import annotations

from dataclasses import dataclass, field

from .local_service_ref_structure import LocalServiceRefStructure
from .name_of_class_customer_service_ref_structure_type import (
    NameOfClassCustomerServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerServiceRefStructure(LocalServiceRefStructure):
    name_of_ref_class: NameOfClassCustomerServiceRefStructureType = field(
        default=NameOfClassCustomerServiceRefStructureType.CUSTOMER_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
