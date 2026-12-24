from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.code_type import CodeType
from aixm.models.compass_point_enumeration import CompassPointEnumeration
from aixm.models.reference_type import ReferenceType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DirectionDescriptionType:
    """
    direction descriptions are specified by a compass point code, a
    keyword, a textual description or a reference to a description.

    A gml:compassPoint is specified by a simple enumeration. In addition,
    thre elements to contain text-based descriptions of direction are
    provided. If the direction is specified using a term from a list,
    gml:keyword should be used, and the list indicated using the value of
    the codeSpace attribute. if the direction is decribed in prose,
    gml:direction or gml:reference should be used, allowing the value to be
    included inline or by reference.
    """

    choice: CompassPointEnumeration | CodeType | str | ReferenceType | None = (
        field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "compassPoint",
                        "type": CompassPointEnumeration,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                    {
                        "name": "keyword",
                        "type": CodeType,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                    {
                        "name": "description",
                        "type": str,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                    {
                        "name": "reference",
                        "type": ReferenceType,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                ),
            },
        )
    )
