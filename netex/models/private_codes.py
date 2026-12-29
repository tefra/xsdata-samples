from __future__ import annotations

from dataclasses import dataclass

from .private_codes_structure import PrivateCodesStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PrivateCodes(PrivateCodesStructure):
    """
    A list of private codes that uniquely identify the element.

    May be used for inter-operating with other (legacy) systems. +v2.0.
    """

    class Meta:
        name = "privateCodes"
        namespace = "http://www.netex.org.uk/netex"
