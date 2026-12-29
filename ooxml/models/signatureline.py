from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_signature_line import CtSignatureLine

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class Signatureline(CtSignatureLine):
    class Meta:
        name = "signatureline"
        namespace = "urn:schemas-microsoft-com:office:office"
