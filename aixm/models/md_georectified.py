from __future__ import annotations

from dataclasses import dataclass

from aixm.models.md_georectified_type import MdGeorectifiedType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdGeorectified(MdGeorectifiedType):
    class Meta:
        name = "MD_Georectified"
        namespace = "http://www.isotc211.org/2005/gmd"
