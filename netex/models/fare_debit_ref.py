from __future__ import annotations

from dataclasses import dataclass

from .fare_debit_ref_structure import FareDebitRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareDebitRef(FareDebitRefStructure):
    """
    Reference to a FARE DEBIT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
