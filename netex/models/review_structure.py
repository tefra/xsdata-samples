from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate

from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ReviewStructure:
    """
    Type for Review.

    Attributes:
        date: Date of the review
        ranking: Rating attributed by the reviewer (1 to 5, and the
            higher is the better)
        comment: Comment associated with the review
        user_acronym: Acronym name of the reviewer
    """

    date: XmlDate | None = field(
        default=None,
        metadata={
            "name": "Date",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    ranking: int = field(
        metadata={
            "name": "Ranking",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_inclusive": 1,
            "max_inclusive": 5,
        }
    )
    comment: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Comment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    user_acronym: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "UserAcronym",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
