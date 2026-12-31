from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal as Decimal_

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class Decimal:
    class Meta:
        namespace = "http://www.isotc211.org/2005/gco"

    value: Decimal_ = field()
