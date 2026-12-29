from __future__ import annotations

from dataclasses import dataclass, field

from .multi_surface import MultiSurface
from .nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class MultiSurfacePropertyType:
    """
    A property that has a collection of surfaces as its value domain may
    either be an appropriate geometry element encapsulated in an element of
    this type or an XLink reference to a remote geometry element (where
    remote includes geometry elements located elsewhere in the same
    document).

    Either the reference or the contained element shall be given, but
    neither both nor none.
    """

    multi_surface: MultiSurface | None = field(
        default=None,
        metadata={
            "name": "MultiSurface",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
        },
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
