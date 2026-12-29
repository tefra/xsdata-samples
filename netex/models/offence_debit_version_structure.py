from __future__ import annotations

from dataclasses import dataclass

from .fare_debit_version_structure import FareDebitVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OffenceDebitVersionStructure(FareDebitVersionStructure):
    """
    Type for OFFENCE DEBIT.
    """

    class Meta:
        name = "OffenceDebit_VersionStructure"
