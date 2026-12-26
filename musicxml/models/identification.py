from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.creator import Creator
from musicxml.models.encoding import Encoding
from musicxml.models.miscellaneous import Miscellaneous
from musicxml.models.relation import Relation
from musicxml.models.rights import Rights
from musicxml.models.source import Source


@dataclass(kw_only=True)
class Identification:
    class Meta:
        name = "identification"

    creator: list[Creator] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    rights: list[Rights] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    encoding: Encoding | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    source: Source | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    relation: list[Relation] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    miscellaneous: Miscellaneous | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
