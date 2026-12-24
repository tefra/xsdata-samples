from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from aixm.models.abstract_curve_segment_type import AbstractCurveSegmentType
from aixm.models.abstract_curve_type import AbstractCurveType
from aixm.models.abstract_ring_type import AbstractRingType
from aixm.models.actuate_type import ActuateType
from aixm.models.aggregation_type import AggregationType
from aixm.models.arc import Arc
from aixm.models.arc_by_bulge import ArcByBulge
from aixm.models.arc_by_center_point import ArcByCenterPoint
from aixm.models.arc_string import ArcString
from aixm.models.arc_string_by_bulge import ArcStringByBulge
from aixm.models.bezier import Bezier
from aixm.models.bspline import Bspline
from aixm.models.circle import Circle
from aixm.models.circle_by_center_point import CircleByCenterPoint
from aixm.models.clothoid import Clothoid
from aixm.models.code_vertical_datum_type import CodeVerticalDatumType
from aixm.models.cubic_spline import CubicSpline
from aixm.models.geodesic import Geodesic
from aixm.models.geodesic_string import GeodesicString
from aixm.models.length_type import LengthType
from aixm.models.line_string import LineString
from aixm.models.line_string_segment import LineStringSegment
from aixm.models.linear_ring import LinearRing
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.note_property_type import NotePropertyType
from aixm.models.show_type import ShowType
from aixm.models.sign_type import SignType
from aixm.models.type_type import TypeType
from aixm.models.val_distance_signed_type import ValDistanceSignedType
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType
from aixm.models.vector_type import VectorType


@dataclass(kw_only=True)
class CurvePropertyType1:
    """
    A property that has a curve as its value domain may either be an
    appropriate geometry element encapsulated in an element of this type or
    an XLink reference to a remote geometry element (where remote includes
    geometry elements located elsewhere in the same document).

    Either the reference or the contained element shall be given, but
    neither both nor none.
    """

    class Meta:
        name = "CurvePropertyType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    choice: (
        CompositeCurve
        | OrientableCurve
        | ElevatedCurve
        | Curve2
        | Curve1
        | Ring
        | LinearRing
        | LineString
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "CompositeCurve",
                    "type": ForwardRef("CompositeCurve"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "OrientableCurve",
                    "type": ForwardRef("OrientableCurve"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ElevatedCurve",
                    "type": ForwardRef("ElevatedCurve"),
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Curve",
                    "type": ForwardRef("Curve2"),
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Curve",
                    "type": ForwardRef("Curve1"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Ring",
                    "type": ForwardRef("Ring"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "LinearRing",
                    "type": LinearRing,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "LineString",
                    "type": LineString,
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
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class OffsetCurveType(AbstractCurveSegmentType):
    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    offset_base: CurvePropertyType1 = field(
        metadata={
            "name": "offsetBase",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    distance: LengthType = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    ref_direction: VectorType | None = field(
        default=None,
        metadata={
            "name": "refDirection",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )


@dataclass(kw_only=True)
class BaseCurve(CurvePropertyType1):
    """
    The property baseCurve references or contains the base curve, i.e. it
    either references the base curve via the XLink-attributes or contains
    the curve element.

    A curve element is any element which is substitutable for
    AbstractCurve. The base curve has positive orientation.
    """

    class Meta:
        name = "baseCurve"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CurveMember(CurvePropertyType1):
    class Meta:
        name = "curveMember"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CompositeCurveType(AbstractCurveType):
    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    curve_member: list[CurveMember] = field(
        default_factory=list,
        metadata={
            "name": "curveMember",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
            "min_occurs": 1,
        },
    )
    aggregation_type: AggregationType | None = field(
        default=None,
        metadata={
            "name": "aggregationType",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class OffsetCurve(OffsetCurveType):
    """
    An offset curve is a curve at a constant distance from the basis curve.
    offsetBase is the base curve from which this curve is defined as an
    offset. distance and refDirection have the same meaning as specified in
    ISO 19107:2003, 6.4.23.

    The content model follows the general pattern for the encoding of curve
    segments.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class OrientableCurveType(AbstractCurveType):
    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    base_curve: BaseCurve = field(
        metadata={
            "name": "baseCurve",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    orientation: SignType = field(
        default=SignType.PLUS_SIGN,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class RingType(AbstractRingType):
    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    curve_member: list[CurveMember] = field(
        default_factory=list,
        metadata={
            "name": "curveMember",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
            "min_occurs": 1,
        },
    )
    aggregation_type: AggregationType | None = field(
        default=None,
        metadata={
            "name": "aggregationType",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CompositeCurve(CompositeCurveType):
    """
    A gml:CompositeCurve is represented by a sequence of (orientable)
    curves such that each curve in the sequence terminates at the start
    point of the subsequent curve in the list. curveMember references or
    contains inline one curve in the composite curve.

    The curves are contiguous, the collection of curves is ordered.
    Therefore, if provided, the aggregationType attribute shall have the
    value "sequence".
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CurveSegmentArrayPropertyType:
    """
    gml:CurveSegmentArrayPropertyType is a container for an array of curve
    segments.
    """

    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    choice: list[
        Geodesic
        | GeodesicString
        | Clothoid
        | OffsetCurve
        | Bezier
        | Bspline
        | CubicSpline
        | CircleByCenterPoint
        | ArcByCenterPoint
        | ArcByBulge
        | ArcStringByBulge
        | Circle
        | Arc
        | ArcString
        | LineStringSegment
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Geodesic",
                    "type": Geodesic,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeodesicString",
                    "type": GeodesicString,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Clothoid",
                    "type": Clothoid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "OffsetCurve",
                    "type": OffsetCurve,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Bezier",
                    "type": Bezier,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "BSpline",
                    "type": Bspline,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CubicSpline",
                    "type": CubicSpline,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CircleByCenterPoint",
                    "type": CircleByCenterPoint,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ArcByCenterPoint",
                    "type": ArcByCenterPoint,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ArcByBulge",
                    "type": ArcByBulge,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ArcStringByBulge",
                    "type": ArcStringByBulge,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Circle",
                    "type": Circle,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Arc",
                    "type": Arc,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ArcString",
                    "type": ArcString,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "LineStringSegment",
                    "type": LineStringSegment,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class OrientableCurve(OrientableCurveType):
    """
    OrientableCurve consists of a curve and an orientation.

    If the orientation is "+", then the OrientableCurve is identical to the
    baseCurve. If the orientation is "-", then the OrientableCurve is
    related to another AbstractCurve with a parameterization that reverses
    the sense of the curve traversal.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Ring(RingType):
    """
    A ring is used to represent a single connected component of a surface
    boundary as specified in ISO 19107:2003, 6.3.6.

    Every gml:curveMember references or contains one curve, i.e. any
    element which is substitutable for gml:AbstractCurve. In the context of
    a ring, the curves describe the boundary of the surface. The sequence
    of curves shall be contiguous and connected in a cycle. If provided,
    the aggregationType attribute shall have the value "sequence".
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Segments(CurveSegmentArrayPropertyType):
    """
    This property element contains a list of curve segments.

    The order of the elements is significant and shall be preserved when
    processing the array.
    """

    class Meta:
        name = "segments"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CurveType1(AbstractCurveType):
    class Meta:
        name = "CurveType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    segments: Segments = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )


@dataclass(kw_only=True)
class CurveType2(CurveType1):
    class Meta:
        name = "CurveType"
        target_namespace = "http://www.aixm.aero/schema/5.1.1"

    horizontal_accuracy: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "horizontalAccuracy",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )


@dataclass(kw_only=True)
class Curve1(CurveType1):
    """
    A curve is a 1-dimensional primitive.

    Curves are continuous, connected, and have a measurable length in terms
    of the coordinate system. A curve is composed of one or more curve
    segments. Each curve segment within a curve may be defined using a
    different interpolation method. The curve segments are connected to one
    another, with the end point of each segment except the last being the
    start point of the next segment in the segment list. The orientation of
    the curve is positive. The element segments encapsulates the segments
    of the curve.
    """

    class Meta:
        name = "Curve"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Curve2(CurveType2):
    class Meta:
        name = "Curve"
        namespace = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ElevatedCurveType(CurveType2):
    class Meta:
        target_namespace = "http://www.aixm.aero/schema/5.1.1"

    elevation: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    geoid_undulation: ValDistanceSignedType | None = field(
        default=None,
        metadata={
            "name": "geoidUndulation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    vertical_datum: CodeVerticalDatumType | None = field(
        default=None,
        metadata={
            "name": "verticalDatum",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    vertical_accuracy: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "verticalAccuracy",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[ElevatedCurveType.Extension] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )

    @dataclass(kw_only=True)
    class Extension:
        owns: bool = field(
            default=False,
            metadata={
                "type": "Attribute",
            },
        )


@dataclass(kw_only=True)
class ElevatedCurve(ElevatedCurveType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
