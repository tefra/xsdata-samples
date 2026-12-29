from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_curve import CtCurve

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Curve(CtCurve):
    class Meta:
        name = "curve"
        namespace = "urn:schemas-microsoft-com:vml"
