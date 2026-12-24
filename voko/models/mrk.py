from __future__ import annotations

from dataclasses import dataclass, field

from voko.models.ekz import Ref


@dataclass(kw_only=True)
class Mrk:
    class Meta:
        name = "mrk"

    stl: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    cel: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "name": "ref",
                    "type": Ref,
                },
            ),
        },
    )
