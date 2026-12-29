from __future__ import annotations

from dataclasses import dataclass

from .offence_debit_ref_structure import OffenceDebitRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OffenceDebitRef(OffenceDebitRefStructure):
    """
    Reference to a OFFENCE DEBIT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
