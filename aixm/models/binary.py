from __future__ import annotations

from dataclasses import dataclass

from aixm.models.binary_type import BinaryType

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class Binary(BinaryType):
    class Meta:
        namespace = "http://www.isotc211.org/2005/gco"
