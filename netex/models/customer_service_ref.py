from __future__ import annotations

from dataclasses import dataclass

from .customer_service_ref_structure import CustomerServiceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerServiceRef(CustomerServiceRefStructure):
    """
    Identifier of an CUSTOMER SERVICE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
