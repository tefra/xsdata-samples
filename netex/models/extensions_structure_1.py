from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ExtensionsStructure1:
    """
    Type for Extensions to schema.

    Wraps an 'any' tag to ensure decidability.

    Attributes:
        any_element: Placeholder for user extensions.
    """

    class Meta:
        name = "ExtensionsStructure"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
