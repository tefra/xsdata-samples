from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class SourceDimensions:
    """
    gml:sourceDimensions is the number of dimensions in the source CRS of
    this operation method.
    """

    class Meta:
        name = "sourceDimensions"
        namespace = "http://www.opengis.net/gml/3.2"

    value: int = field()
