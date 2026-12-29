from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .type_of_customer_account import TypeOfCustomerAccount
from .type_of_customer_account_ref import TypeOfCustomerAccountRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypesOfCustomerAccountRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of TYPE OF CUSTOMER ACCOUNTs.
    """

    class Meta:
        name = "typesOfCustomerAccount_RelStructure"

    type_of_customer_account_ref_or_type_of_customer_account: Sequence[
        TypeOfCustomerAccountRef | TypeOfCustomerAccount
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TypeOfCustomerAccountRef",
                    "type": TypeOfCustomerAccountRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TypeOfCustomerAccount",
                    "type": TypeOfCustomerAccount,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
