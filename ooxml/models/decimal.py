from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal as Decimal_

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
)


@dataclass(kw_only=True)
class Decimal:
    class Meta:
        name = "decimal"
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"

    value: Decimal_ = field()
