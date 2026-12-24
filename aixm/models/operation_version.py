from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class OperationVersion:
    """
    gml:operationVersion is the version of the coordinate transformation
    (i.e., instantiation due to the stochastic nature of the parameters).

    Mandatory when describing a transformation, and should not be supplied
    for a conversion.
    """

    class Meta:
        name = "operationVersion"
        namespace = "http://www.opengis.net/gml/3.2"

    value: str = field()
