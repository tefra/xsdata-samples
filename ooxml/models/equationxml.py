from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_equation_xml import CtEquationXml

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class Equationxml(CtEquationXml):
    class Meta:
        name = "equationxml"
        namespace = "urn:schemas-microsoft-com:office:office"
