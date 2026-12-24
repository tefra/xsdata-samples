from __future__ import annotations

from dataclasses import dataclass

from aixm.models.md_browse_graphic_type import MdBrowseGraphicType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdBrowseGraphic(MdBrowseGraphicType):
    class Meta:
        name = "MD_BrowseGraphic"
        namespace = "http://www.isotc211.org/2005/gmd"
