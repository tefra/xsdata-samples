from __future__ import annotations

from dataclasses import dataclass

from .fare_debit_version_structure import FareDebitVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareProductSaleDebitVersionStructure(FareDebitVersionStructure):
    """
    Type for FARE PRODUCT SALES DEBIT.
    """

    class Meta:
        name = "FareProductSaleDebit_VersionStructure"
