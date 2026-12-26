from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.root_alter import RootAlter
from musicxml.models.root_step import RootStep


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"

    root_step: RootStep = field(
        metadata={
            "name": "root-step",
            "type": "Element",
        }
    )
    root_alter: RootAlter | None = field(
        default=None,
        metadata={
            "name": "root-alter",
            "type": "Element",
        },
    )
