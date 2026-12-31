from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class FieldSliceReferenceGroupAddressSpaceRef:
    class Meta:
        global_type = False

    address_space_ref: str = field(
        metadata={
            "name": "addressSpaceRef",
            "type": "Attribute",
        }
    )
