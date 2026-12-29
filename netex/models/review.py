from __future__ import annotations

from dataclasses import dataclass

from .review_structure import ReviewStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Review(ReviewStructure):
    """
    A review of a diver or of a traveller. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
