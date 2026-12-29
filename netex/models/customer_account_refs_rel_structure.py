from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .customer_account_ref import CustomerAccountRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomerAccountRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of references to CUSTOMER ACCOUNT.
    """

    class Meta:
        name = "customerAccountRefs_RelStructure"

    customer_account_ref: Sequence[CustomerAccountRef] = field(
        default_factory=list,
        metadata={
            "name": "CustomerAccountRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
