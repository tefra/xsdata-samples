from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ContractTypeEnumeration(StrEnum):
    """
    Allowed values for TYPE OF CONTRACT. +v2.0.
    """

    FORMAL = "formal"
    INFORMAL = "informal"
    WRITTEN = "written"
    ORAL = "oral"
    PLAIN_UNDERSTOOD = "plainUnderstood"
