from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .type_of_customer_account_ref import TypeOfCustomerAccountRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfCustomerAccountRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of TYPEs OF CUSTOMER ACCOUNT .
    """

    class Meta:
        name = "typeOfCustomerAccountRefs_RelStructure"

    type_of_customer_account_ref: Sequence[TypeOfCustomerAccountRef] = field(
        default_factory=list,
        metadata={
            "name": "TypeOfCustomerAccountRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
