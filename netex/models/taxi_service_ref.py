from __future__ import annotations

from dataclasses import dataclass

from .taxi_service_ref_structure import TaxiServiceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TaxiServiceRef(TaxiServiceRefStructure):
    """
    Identifier of an TAXI SERVICE. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
