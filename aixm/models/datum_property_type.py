from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.actuate_type import ActuateType
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.sc_crs_property_type import (
    EngineeringDatum1,
    GeodeticDatum1,
    ImageDatum1,
    TemporalDatum1,
    VerticalDatum1,
)
from aixm.models.show_type import ShowType
from aixm.models.type_type import TypeType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DatumPropertyType:
    """
    gml:DatumPropertyType is a property type for association roles to a
    datum, either referencing or containing the definition of that datum.
    """

    choice: (
        TemporalDatum1
        | VerticalDatum1
        | ImageDatum1
        | EngineeringDatum1
        | GeodeticDatum1
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TemporalDatum",
                    "type": TemporalDatum1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "VerticalDatum",
                    "type": VerticalDatum1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ImageDatum",
                    "type": ImageDatum1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "EngineeringDatum",
                    "type": EngineeringDatum1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeodeticDatum",
                    "type": GeodeticDatum1,
                    "namespace": "http://www.opengis.net/gml/3.2",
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
