from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.surface_property_type_1 import Shell

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ShellPropertyType:
    """
    A property with the content model of gml:ShellPropertyType encapsulates
    a shell to represent a component of a solid boundary.
    """

    shell: Shell = field(
        metadata={
            "name": "Shell",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
