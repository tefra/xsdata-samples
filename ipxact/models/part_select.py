from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.indices import Indices
from ipxact.models.range import Range

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class PartSelect:
    """
    Bit range definition.
    """

    class Meta:
        name = "partSelect"
        namespace = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"

    indices_or_range: list[Indices | Range] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "indices",
                    "type": Indices,
                },
                {
                    "name": "range",
                    "type": Range,
                },
            ),
            "min_occurs": 1,
            "max_occurs": 2,
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
            "id": True,
        },
    )
