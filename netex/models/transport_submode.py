from __future__ import annotations

from dataclasses import dataclass

from .transport_submode_structure import TransportSubmodeStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransportSubmode(TransportSubmodeStructure):
    """
    A submode of a public or private TRANSPORT MODE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
