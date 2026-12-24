from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_md_spatial_representation_type import (
    AbstractMdSpatialRepresentationType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class AbstractMdSpatialRepresentation(AbstractMdSpatialRepresentationType):
    class Meta:
        name = "AbstractMD_SpatialRepresentation"
        namespace = "http://www.isotc211.org/2005/gmd"
