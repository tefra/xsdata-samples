from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .review import Review

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ReviewsRelStructure:
    """
    Type for collection of reviews.
    """

    class Meta:
        name = "reviews_RelStructure"

    review: Sequence[Review] = field(
        default_factory=list,
        metadata={
            "name": "Review",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
