from __future__ import annotations

from dataclasses import dataclass

from .fare_debit_version_structure import FareDebitVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TripDebitVersionStructure(FareDebitVersionStructure):
    """
    Type for TRIP DEBIT.
    """

    class Meta:
        name = "TripDebit_VersionStructure"
