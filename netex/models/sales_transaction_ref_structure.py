from __future__ import annotations

from dataclasses import dataclass, field

from .fare_contract_entry_ref_structure import FareContractEntryRefStructure
from .name_of_class_sales_transaction_ref_structure_type import (
    NameOfClassSalesTransactionRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SalesTransactionRefStructure(FareContractEntryRefStructure):
    """
    Type for Reference to a SALES TRANSACTION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SalesTransactionRefStructure
    """

    name_of_ref_class: NameOfClassSalesTransactionRefStructureType = field(
        default=NameOfClassSalesTransactionRefStructureType.SALES_TRANSACTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
