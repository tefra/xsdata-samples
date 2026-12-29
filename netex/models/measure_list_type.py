from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class MeasureListType:
    """
    gml:MeasureListType provides for a list of quantities.
    """

    value: Sequence[float] = field(
        default_factory=list,
        metadata={
            "tokens": True,
        },
    )
    uom: str = field(
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[^: \n\r\t]+|([a-zA-Z][a-zA-Z0-9\-\+\.]*:|\.\./|\./|#).*)$",
        }
    )
