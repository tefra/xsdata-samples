from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class MultipleDatesGroupDay:
    class Meta:
        global_type = False

    date: str = field(
        metadata={
            "name": "Date",
            "type": "Attribute",
            "pattern": r"^(?:[0-9]{4}-[0-9]{2}-[0-9]{2})$",
        }
    )
