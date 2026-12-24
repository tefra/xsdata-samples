from __future__ import annotations

from dataclasses import dataclass

from aixm.models.md_keywords_type import MdKeywordsType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdKeywords(MdKeywordsType):
    class Meta:
        name = "MD_Keywords"
        namespace = "http://www.isotc211.org/2005/gmd"
