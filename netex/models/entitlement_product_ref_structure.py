from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_entitlement_product_ref_structure_type import (
    NameOfClassEntitlementProductRefStructureType,
)
from .service_access_right_ref_structure import ServiceAccessRightRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EntitlementProductRefStructure(ServiceAccessRightRefStructure):
    """
    Type for Reference to a ENTITLEMENT PRODUCT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            EntitlementProductRefStructure
    """

    name_of_ref_class: NameOfClassEntitlementProductRefStructureType = field(
        default=NameOfClassEntitlementProductRefStructureType.ENTITLEMENT_PRODUCT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
