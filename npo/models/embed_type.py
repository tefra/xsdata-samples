from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.group import Group
from npo.models.program import Program
from npo.models.segment import Segment

__NAMESPACE__ = "urn:vpro:pages:2013"


@dataclass(kw_only=True)
class EmbedType:
    class Meta:
        name = "embedType"

    title: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:pages:2013",
        },
    )
    description: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:pages:2013",
        },
    )
    group: Group | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:media:2009",
        },
    )
    program: Program | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:media:2009",
        },
    )
    segment: Segment | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:media:2009",
        },
    )
