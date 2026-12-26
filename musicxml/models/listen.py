from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.assess import Assess
from musicxml.models.other_listen import OtherListen
from musicxml.models.wait import Wait


@dataclass(kw_only=True)
class Listen:
    class Meta:
        name = "listen"

    assess_or_wait_or_other_listen: list[Assess | Wait | OtherListen] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "assess",
                    "type": Assess,
                },
                {
                    "name": "wait",
                    "type": Wait,
                },
                {
                    "name": "other-listen",
                    "type": OtherListen,
                },
            ),
            "min_occurs": 1,
        },
    )
