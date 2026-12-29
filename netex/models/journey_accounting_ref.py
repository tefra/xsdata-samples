from __future__ import annotations

from dataclasses import dataclass

from .journey_accounting_ref_structure import JourneyAccountingRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyAccountingRef(JourneyAccountingRefStructure):
    """
    Reference to a JOURNEY ACCOUNTING.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
