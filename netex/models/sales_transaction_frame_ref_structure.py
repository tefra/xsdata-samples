from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_sales_transaction_frame_ref_structure_type import (
    NameOfClassSalesTransactionFrameRefStructureType,
)
from .version_frame_ref_structure import VersionFrameRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SalesTransactionFrameRefStructure(VersionFrameRefStructure):
    """
    Type for a reference to a SALES TRANSACTION FRAME.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SalesTransactionFrameRefStructure
    """

    name_of_ref_class: NameOfClassSalesTransactionFrameRefStructureType = field(
        default=NameOfClassSalesTransactionFrameRefStructureType.SALES_TRANSACTION_FRAME,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
