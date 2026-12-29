from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CodeListType:
    """
    gml:CodeListType provides for lists of terms.

    The values in an instance element shall all be valid according to the
    rules of the dictionary, classification scheme, or authority identified
    by the value of its codeSpace attribute.
    """

    value: Sequence[str] = field(
        default_factory=list,
        metadata={
            "tokens": True,
        },
    )
    code_space: str | None = field(
        default=None,
        metadata={
            "name": "codeSpace",
            "type": "Attribute",
        },
    )
