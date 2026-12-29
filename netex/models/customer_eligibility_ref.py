from __future__ import annotations

from dataclasses import dataclass

from .customer_eligibility_ref_structure import CustomerEligibilityRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerEligibilityRef(CustomerEligibilityRefStructure):
    """
    Reference to a CUSTOMER ELIGIBILITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
