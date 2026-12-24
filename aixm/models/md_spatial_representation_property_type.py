from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.actuate_type import ActuateType
from aixm.models.md_georectified import MdGeorectified
from aixm.models.md_georeferenceable import MdGeoreferenceable
from aixm.models.md_grid_spatial_representation import (
    MdGridSpatialRepresentation,
)
from aixm.models.md_vector_spatial_representation import (
    MdVectorSpatialRepresentation,
)
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.show_type import ShowType
from aixm.models.type_type import TypeType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdSpatialRepresentationPropertyType:
    class Meta:
        name = "MD_SpatialRepresentation_PropertyType"

    choice: (
        MdVectorSpatialRepresentation
        | MdGeorectified
        | MdGeoreferenceable
        | MdGridSpatialRepresentation
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "MD_VectorSpatialRepresentation",
                    "type": MdVectorSpatialRepresentation,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_Georectified",
                    "type": MdGeorectified,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_Georeferenceable",
                    "type": MdGeoreferenceable,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_GridSpatialRepresentation",
                    "type": MdGridSpatialRepresentation,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
            ),
        },
    )
    type_value: TypeType = field(
        init=False,
        default=TypeType.SIMPLE,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    arcrole: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    title: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    show: ShowType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    actuate: ActuateType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    uuidref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "namespace": "http://www.isotc211.org/2005/gco",
            "pattern": r"other:\w{2,}",
        },
    )
