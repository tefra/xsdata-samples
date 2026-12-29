from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_complex import CtComplex

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class Complex(CtComplex):
    class Meta:
        name = "complex"
        namespace = "urn:schemas-microsoft-com:office:office"
