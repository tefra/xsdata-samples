from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_object_type import AbstractObjectType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class AbstractMdSpatialRepresentationType(AbstractObjectType):
    """
    Digital mechanism used to represent spatial information.
    """

    class Meta:
        name = "AbstractMD_SpatialRepresentation_Type"
