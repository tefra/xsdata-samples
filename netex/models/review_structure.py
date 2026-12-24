from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate

from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ReviewStructure:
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
