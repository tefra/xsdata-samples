from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class MultipleDatesGroupDaysRange:
    class Meta:
        global_type = False

    from_date: str = field(
        metadata={
            "name": "FromDate",
            "type": "Attribute",
            "pattern": r"^(?:[0-9]{4}-[0-9]{2}-[0-9]{2})$",
        }
    )
    to_date: str = field(
        metadata={
            "name": "ToDate",
            "type": "Attribute",
            "pattern": r"^(?:[0-9]{4}-[0-9]{2}-[0-9]{2})$",
        }
    )
    week_days: str | None = field(
        default=None,
        metadata={
            "name": "WeekDays",
            "type": "Attribute",
            "pattern": r"^(?:[S_][M_][T_][W_][T_][F_][S_])$",
        },
    )
