from __future__ import annotations

from dataclasses import dataclass

from aixm.models.md_georeferenceable_type import MdGeoreferenceableType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdGeoreferenceable(MdGeoreferenceableType):
    class Meta:
        name = "MD_Georeferenceable"
        namespace = "http://www.isotc211.org/2005/gmd"
