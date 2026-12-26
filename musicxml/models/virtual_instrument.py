from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.virtual_library import VirtualLibrary
from musicxml.models.virtual_name import VirtualName


@dataclass(kw_only=True)
class VirtualInstrument:
    class Meta:
        name = "virtual-instrument"

    virtual_library: VirtualLibrary | None = field(
        default=None,
        metadata={
            "name": "virtual-library",
            "type": "Element",
        },
    )
    virtual_name: VirtualName | None = field(
        default=None,
        metadata={
            "name": "virtual-name",
            "type": "Element",
        },
    )
