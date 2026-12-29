from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassOffenceDebitRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    OffenceDebit.
    """

    OFFENCE_DEBIT = "OffenceDebit"
