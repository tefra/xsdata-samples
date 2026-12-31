from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class FieldSliceReferenceGroupMemoryMapRef:
    class Meta:
        global_type = False

    memory_map_ref: str = field(
        metadata={
            "name": "memoryMapRef",
            "type": "Attribute",
        }
    )
