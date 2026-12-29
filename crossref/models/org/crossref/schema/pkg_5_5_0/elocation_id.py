from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class ElocationId:
    """
    article identifier or e-location id of the item.
    """

    class Meta:
        name = "elocation_id"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field()
