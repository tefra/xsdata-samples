from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.reset import Reset

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class FieldDefinitionGroupResets:
    """
    :ivar reset: BitField reset value
    """

    class Meta:
        global_type = False

    reset: list[Reset] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
            "min_occurs": 1,
        },
    )
