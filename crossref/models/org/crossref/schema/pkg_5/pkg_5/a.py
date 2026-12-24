from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class A:
    """
    content is "Inline" except that anchors shouldn't be nested.
    """

    class Meta:
        name = "a"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field()
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
