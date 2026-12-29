from __future__ import annotations

from dataclasses import dataclass

from .fare_product_sale_debit_ref_structure import (
    FareProductSaleDebitRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareProductSaleDebitRef(FareProductSaleDebitRefStructure):
    """
    Reference to a FARE PRODUCT SALES DEBIT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
