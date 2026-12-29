from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ExtensionsStructure2:
    """
    Type for Extensions to schema.

    Wraps an 'any' tag to ensure decidability.

    Attributes:
        any_element: Placeholder for user extensions.
    """

    class Meta:
        name = "ExtensionsStructure"

    any_element: Sequence[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
