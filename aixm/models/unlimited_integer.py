from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.unlimited_integer_type import UnlimitedIntegerType

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class UnlimitedInteger(UnlimitedIntegerType):
    class Meta:
        nillable = True
        namespace = "http://www.isotc211.org/2005/gco"

    value: int | None = field(
        metadata={
            "nillable": True,
        }
    )
