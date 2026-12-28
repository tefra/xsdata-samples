from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from aixm.models.abstract_gmltype import AbstractGmltype
from aixm.models.abstract_time_primitive_type import (
    TimeEdge,
    TimeInstant,
    TimeNode,
    TimePeriod,
)
from aixm.models.actuate_type import ActuateType
from aixm.models.aggregation_type import AggregationType
from aixm.models.boolean_1 import Boolean1
from aixm.models.boolean_list import BooleanList
from aixm.models.category import Category
from aixm.models.category_extent import CategoryExtent
from aixm.models.category_list import CategoryList
from aixm.models.count import Count
from aixm.models.count_extent import CountExtent
from aixm.models.count_list import CountList
from aixm.models.curve_property_type_1 import (
    CompositeCurve,
    Curve1,
    Curve2,
    ElevatedCurve,
    OrientableCurve,
    Ring,
)
from aixm.models.elevated_point import ElevatedPoint
from aixm.models.elevated_surface import ElevatedSurface
from aixm.models.geometric_complex import GeometricComplex
from aixm.models.geometry_array_property_type import MultiGeometry
from aixm.models.grid import Grid
from aixm.models.line_string import LineString
from aixm.models.linear_ring import LinearRing
from aixm.models.multi_curve import MultiCurve
from aixm.models.multi_point import MultiPoint
from aixm.models.multi_solid import MultiSolid
from aixm.models.multi_surface import MultiSurface
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.null import Null
from aixm.models.point_1 import Point1
from aixm.models.point_2 import Point2
from aixm.models.polygon import Polygon
from aixm.models.polyhedral_surface import PolyhedralSurface
from aixm.models.quantity import Quantity
from aixm.models.quantity_extent import QuantityExtent
from aixm.models.quantity_list import QuantityList
from aixm.models.rectified_grid import RectifiedGrid
from aixm.models.show_type import ShowType
from aixm.models.solid import Solid
from aixm.models.solid_property_type import CompositeSolid
from aixm.models.surface_1 import Surface1
from aixm.models.surface_2 import Surface2
from aixm.models.surface_property_type_1 import (
    CompositeSurface,
    OrientableSurface,
    Shell,
)
from aixm.models.time_topology_complex import TimeTopologyComplex
from aixm.models.tin import Tin
from aixm.models.triangulated_surface import TriangulatedSurface
from aixm.models.type_type import TypeType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ValueArrayPropertyType:
    choice: list[
        QuantityExtent
        | CountExtent
        | CategoryExtent
        | ValueArray
        | CompositeValue
        | QuantityList
        | CountList
        | CategoryList
        | BooleanList
        | Quantity
        | Count
        | Category
        | Boolean1
        | RectifiedGrid
        | Grid
        | GeometricComplex
        | MultiSolid
        | MultiSurface
        | MultiCurve
        | MultiPoint
        | MultiGeometry
        | CompositeSolid
        | Solid
        | CompositeSurface
        | Shell
        | OrientableSurface
        | ElevatedSurface
        | Surface2
        | Tin
        | TriangulatedSurface
        | PolyhedralSurface
        | Surface1
        | Polygon
        | CompositeCurve
        | OrientableCurve
        | ElevatedCurve
        | Curve2
        | Curve1
        | Ring
        | LinearRing
        | LineString
        | ElevatedPoint
        | Point2
        | Point1
        | TimeTopologyComplex
        | TimeEdge
        | TimeNode
        | TimePeriod
        | TimeInstant
        | Null
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "QuantityExtent",
                    "type": QuantityExtent,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CountExtent",
                    "type": CountExtent,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CategoryExtent",
                    "type": CategoryExtent,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ValueArray",
                    "type": ForwardRef("ValueArray"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CompositeValue",
                    "type": ForwardRef("CompositeValue"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "QuantityList",
                    "type": QuantityList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CountList",
                    "type": CountList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CategoryList",
                    "type": CategoryList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "BooleanList",
                    "type": BooleanList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Quantity",
                    "type": Quantity,
                    "namespace": "http://www.opengis.net/gml/3.2",
                    "nillable": True,
                },
                {
                    "name": "Count",
                    "type": Count,
                    "namespace": "http://www.opengis.net/gml/3.2",
                    "nillable": True,
                },
                {
                    "name": "Category",
                    "type": Category,
                    "namespace": "http://www.opengis.net/gml/3.2",
                    "nillable": True,
                },
                {
                    "name": "Boolean",
                    "type": Boolean1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                    "nillable": True,
                },
                {
                    "name": "RectifiedGrid",
                    "type": RectifiedGrid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Grid",
                    "type": Grid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeometricComplex",
                    "type": GeometricComplex,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiSolid",
                    "type": MultiSolid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiSurface",
                    "type": MultiSurface,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiCurve",
                    "type": MultiCurve,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiPoint",
                    "type": MultiPoint,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiGeometry",
                    "type": MultiGeometry,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CompositeSolid",
                    "type": CompositeSolid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Solid",
                    "type": Solid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CompositeSurface",
                    "type": CompositeSurface,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Shell",
                    "type": Shell,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "OrientableSurface",
                    "type": OrientableSurface,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ElevatedSurface",
                    "type": ElevatedSurface,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Surface",
                    "type": Surface2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Tin",
                    "type": Tin,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TriangulatedSurface",
                    "type": TriangulatedSurface,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "PolyhedralSurface",
                    "type": PolyhedralSurface,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Surface",
                    "type": Surface1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Polygon",
                    "type": Polygon,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CompositeCurve",
                    "type": CompositeCurve,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "OrientableCurve",
                    "type": OrientableCurve,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ElevatedCurve",
                    "type": ElevatedCurve,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Curve",
                    "type": Curve2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Curve",
                    "type": Curve1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Ring",
                    "type": Ring,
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
                {
                    "name": "ElevatedPoint",
                    "type": ElevatedPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Point",
                    "type": Point2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Point",
                    "type": Point1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeTopologyComplex",
                    "type": TimeTopologyComplex,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeEdge",
                    "type": TimeEdge,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeNode",
                    "type": TimeNode,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimePeriod",
                    "type": TimePeriod,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeInstant",
                    "type": TimeInstant,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Null",
                    "type": Null,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
            "min_occurs": 1,
        },
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ValuePropertyType:
    choice: (
        QuantityExtent
        | CountExtent
        | CategoryExtent
        | ValueArray
        | CompositeValue
        | QuantityList
        | CountList
        | CategoryList
        | BooleanList
        | Quantity
        | Count
        | Category
        | Boolean1
        | RectifiedGrid
        | Grid
        | GeometricComplex
        | MultiSolid
        | MultiSurface
        | MultiCurve
        | MultiPoint
        | MultiGeometry
        | CompositeSolid
        | Solid
        | CompositeSurface
        | Shell
        | OrientableSurface
        | ElevatedSurface
        | Surface2
        | Tin
        | TriangulatedSurface
        | PolyhedralSurface
        | Surface1
        | Polygon
        | CompositeCurve
        | OrientableCurve
        | ElevatedCurve
        | Curve2
        | Curve1
        | Ring
        | LinearRing
        | LineString
        | ElevatedPoint
        | Point2
        | Point1
        | TimeTopologyComplex
        | TimeEdge
        | TimeNode
        | TimePeriod
        | TimeInstant
        | Null
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "QuantityExtent",
                    "type": QuantityExtent,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CountExtent",
                    "type": CountExtent,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CategoryExtent",
                    "type": CategoryExtent,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ValueArray",
                    "type": ForwardRef("ValueArray"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CompositeValue",
                    "type": ForwardRef("CompositeValue"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "QuantityList",
                    "type": QuantityList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CountList",
                    "type": CountList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CategoryList",
                    "type": CategoryList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "BooleanList",
                    "type": BooleanList,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Quantity",
                    "type": Quantity,
                    "namespace": "http://www.opengis.net/gml/3.2",
                    "nillable": True,
                },
                {
                    "name": "Count",
                    "type": Count,
                    "namespace": "http://www.opengis.net/gml/3.2",
                    "nillable": True,
                },
                {
                    "name": "Category",
                    "type": Category,
                    "namespace": "http://www.opengis.net/gml/3.2",
                    "nillable": True,
                },
                {
                    "name": "Boolean",
                    "type": Boolean1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                    "nillable": True,
                },
                {
                    "name": "RectifiedGrid",
                    "type": RectifiedGrid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Grid",
                    "type": Grid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeometricComplex",
                    "type": GeometricComplex,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiSolid",
                    "type": MultiSolid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiSurface",
                    "type": MultiSurface,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiCurve",
                    "type": MultiCurve,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiPoint",
                    "type": MultiPoint,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "MultiGeometry",
                    "type": MultiGeometry,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CompositeSolid",
                    "type": CompositeSolid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Solid",
                    "type": Solid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CompositeSurface",
                    "type": CompositeSurface,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Shell",
                    "type": Shell,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "OrientableSurface",
                    "type": OrientableSurface,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ElevatedSurface",
                    "type": ElevatedSurface,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Surface",
                    "type": Surface2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Tin",
                    "type": Tin,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TriangulatedSurface",
                    "type": TriangulatedSurface,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "PolyhedralSurface",
                    "type": PolyhedralSurface,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Surface",
                    "type": Surface1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Polygon",
                    "type": Polygon,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CompositeCurve",
                    "type": CompositeCurve,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "OrientableCurve",
                    "type": OrientableCurve,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ElevatedCurve",
                    "type": ElevatedCurve,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Curve",
                    "type": Curve2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Curve",
                    "type": Curve1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Ring",
                    "type": Ring,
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
                {
                    "name": "ElevatedPoint",
                    "type": ElevatedPoint,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Point",
                    "type": Point2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "Point",
                    "type": Point1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeTopologyComplex",
                    "type": TimeTopologyComplex,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeEdge",
                    "type": TimeEdge,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeNode",
                    "type": TimeNode,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimePeriod",
                    "type": TimePeriod,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeInstant",
                    "type": TimeInstant,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Null",
                    "type": Null,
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
class ValueComponent(ValuePropertyType):
    """
    Property that refers to, or contains, a Value.
    """

    class Meta:
        name = "valueComponent"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ValueComponents(ValueArrayPropertyType):
    """
    Property that contains Values.
    """

    class Meta:
        name = "valueComponents"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CompositeValueType(AbstractGmltype):
    value_component: list[ValueComponent] = field(
        default_factory=list,
        metadata={
            "name": "valueComponent",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    value_components: ValueComponents | None = field(
        default=None,
        metadata={
            "name": "valueComponents",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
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
class CompositeValue(CompositeValueType):
    """
    gml:CompositeValue is an aggregate value built from other values .

    It contains zero or an arbitrary number of gml:valueComponent elements,
    and zero or one gml:valueComponents property elements. It may be used
    for strongly coupled aggregates (vectors, tensors) or for arbitrary
    collections of values.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ValueArrayType(CompositeValueType):
    code_space: str | None = field(
        default=None,
        metadata={
            "name": "codeSpace",
            "type": "Attribute",
        },
    )
    uom: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[^: \n\r\t]+|([a-zA-Z][a-zA-Z0-9\-\+\.]*:|\.\./|\./|#).*)$",
        },
    )


@dataclass(kw_only=True)
class ValueArray(ValueArrayType):
    """
    A Value Array is used for homogeneous arrays of primitive and aggregate
    values.

    The member values may be scalars, composites, arrays or lists.
    ValueArray has the same content model as CompositeValue, but the member
    values shall be homogeneous. The element declaration contains a
    Schematron constraint which expresses this restriction precisely. Since
    the members are homogeneous, the gml:referenceSystem (uom, codeSpace)
    may be specified on the gml:ValueArray itself and inherited by all the
    members if desired.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
