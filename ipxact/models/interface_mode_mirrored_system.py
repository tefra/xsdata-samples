from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.group import Group

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class InterfaceModeMirroredSystem:
    class Meta:
        global_type = False

    group: Group = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        }
    )
