from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class GmlComplexType:
    """
    Defines the GML instantiation for georeferences.
    """

    class Meta:
        name = "gmlComplexType"

    opengis_net_gml_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "http://www.opengis.net/gml",
        },
    )
