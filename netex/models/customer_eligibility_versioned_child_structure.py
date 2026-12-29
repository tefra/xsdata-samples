from __future__ import annotations

from dataclasses import dataclass, field

from .customer_ref import CustomerRef
from .entity_in_version_structure import VersionedChildStructure
from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerEligibilityVersionedChildStructure(VersionedChildStructure):
    """
    Type for CUSTOMER ELIGIBILITY.

    Attributes:
        name: Name of CUSTOMER ELIGIBILITY.
        customer_ref:
    """

    class Meta:
        name = "CustomerEligibility_VersionedChildStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    customer_ref: CustomerRef | None = field(
        default=None,
        metadata={
            "name": "CustomerRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
