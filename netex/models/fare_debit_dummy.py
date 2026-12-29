from __future__ import annotations

from dataclasses import dataclass

from .entity_in_version_structure import DataManagedObjectStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareDebitDummy(DataManagedObjectStructure):
    """
    Dummy type for FARE DEBIT.
    """

    class Meta:
        name = "FareDebit_Dummy"
        namespace = "http://www.netex.org.uk/netex"
