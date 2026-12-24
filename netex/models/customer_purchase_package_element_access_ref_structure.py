from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class import NameOfClass
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerPurchasePackageElementAccessRefStructure(
    VersionOfObjectRefStructure
):
    name_of_ref_class: NameOfClass = field(
        default=NameOfClass.CUSTOMER_PURCHASE_PACKAGE_ELEMENT_ACCESS,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
