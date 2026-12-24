from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.actuate_type import ActuateType
from aixm.models.code_type import CodeType
from aixm.models.compass_point_enumeration import CompassPointEnumeration
from aixm.models.direction_description_type import DirectionDescriptionType
from aixm.models.direction_vector_type import DirectionVectorType
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.show_type import ShowType
from aixm.models.string_or_ref_type import StringOrRefType
from aixm.models.type_type import TypeType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DirectionPropertyType:
    choice: (
        DirectionVectorType
        | DirectionDescriptionType
        | CompassPointEnumeration
        | CodeType
        | StringOrRefType
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DirectionVector",
                    "type": DirectionVectorType,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DirectionDescription",
                    "type": DirectionDescriptionType,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CompassPoint",
                    "type": CompassPointEnumeration,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DirectionKeyword",
                    "type": CodeType,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DirectionString",
                    "type": StringOrRefType,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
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
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "pattern": r"other:\w{2,}",
        },
    )
    remote_schema: str | None = field(
        default=None,
        metadata={
            "name": "remoteSchema",
            "type": "Attribute",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
