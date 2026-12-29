from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_formulas import CtFormulas

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Formulas(CtFormulas):
    class Meta:
        name = "formulas"
        namespace = "urn:schemas-microsoft-com:vml"
