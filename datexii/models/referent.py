from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.point_coordinates import PointCoordinates
from datexii.models.referent_type_enum_2 import ReferentTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class Referent:
    referent_identifier: str = field(
        metadata={
            "name": "referentIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "max_length": 1024,
        }
    )
    referent_name: str | None = field(
        default=None,
        metadata={
            "name": "referentName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "max_length": 1024,
        },
    )
    referent_type: ReferentTypeEnum2 = field(
        metadata={
            "name": "referentType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    referent_description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "referentDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    point_coordinates: PointCoordinates | None = field(
        default=None,
        metadata={
            "name": "pointCoordinates",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    referent_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_referentExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
