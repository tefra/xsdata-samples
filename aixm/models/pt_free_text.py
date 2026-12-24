from __future__ import annotations

from dataclasses import dataclass

from aixm.models.pt_free_text_type import PtFreeTextType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class PtFreeText(PtFreeTextType):
    class Meta:
        name = "PT_FreeText"
        namespace = "http://www.isotc211.org/2005/gmd"
