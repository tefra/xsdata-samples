from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from aixm.models.actuate_type import ActuateType
from aixm.models.aggregation_type import AggregationType
from aixm.models.modified_coordinate import ModifiedCoordinate
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.sc_crs_property_type import (
    AbstractCoordinateOperationType,
    Conversion1,
)
from aixm.models.show_type import ShowType
from aixm.models.transformation import Transformation
from aixm.models.type_type import TypeType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CoordinateOperationPropertyType:
    """
    gml:CoordinateOperationPropertyType is a property type for association
    roles to a coordinate operation, either referencing or containing the
    definition of that coordinate operation.
    """

    choice: (
        ConcatenatedOperation
        | Transformation
        | Conversion1
        | PassThroughOperation
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ConcatenatedOperation",
                    "type": ForwardRef("ConcatenatedOperation"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Transformation",
                    "type": Transformation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Conversion",
                    "type": Conversion1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "PassThroughOperation",
                    "type": ForwardRef("PassThroughOperation"),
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


@dataclass(kw_only=True)
class CoordOperation(CoordinateOperationPropertyType):
    """
    gml:coordOperation is an association role to a coordinate operation.
    """

    class Meta:
        name = "coordOperation"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class UsesOperation(CoordinateOperationPropertyType):
    class Meta:
        name = "usesOperation"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class UsesSingleOperation(CoordinateOperationPropertyType):
    class Meta:
        name = "usesSingleOperation"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ConcatenatedOperationType(AbstractCoordinateOperationType):
    """
    gml:ConcatenatedOperation is an ordered sequence of two or more
    coordinate operations.

    This sequence of operations is constrained by the requirement that the
    source coordinate reference system of step (n+1) must be the same as
    the target coordinate reference system of step (n). The source
    coordinate reference system of the first step and the target coordinate
    reference system of the last step are the source and target coordinate
    reference system associated with the concatenated operation. Instead of
    a forward operation, an inverse operation may be used for one or more
    of the operation steps mentioned above, if the inverse operation is
    uniquely defined by the forward operation. The gml:coordOperation
    property elements are an ordered sequence of associations to the two or
    more operations used by this concatenated operation. The
    AggregationAttributeGroup should be used to specify that the
    coordOperation associations are ordered.
    """

    uses_operation_or_uses_single_operation_or_coord_operation: list[
        UsesOperation | UsesSingleOperation | CoordOperation
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesOperation",
                    "type": UsesOperation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "usesSingleOperation",
                    "type": UsesSingleOperation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "coordOperation",
                    "type": CoordOperation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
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
class PassThroughOperationType(AbstractCoordinateOperationType):
    modified_coordinate: list[ModifiedCoordinate] = field(
        default_factory=list,
        metadata={
            "name": "modifiedCoordinate",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
            "min_occurs": 1,
        },
    )
    uses_operation_or_uses_single_operation_or_coord_operation: (
        UsesOperation | UsesSingleOperation | CoordOperation | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesOperation",
                    "type": UsesOperation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "usesSingleOperation",
                    "type": UsesSingleOperation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "coordOperation",
                    "type": CoordOperation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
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
class ConcatenatedOperation(ConcatenatedOperationType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class PassThroughOperation(PassThroughOperationType):
    """
    gml:PassThroughOperation is a pass-through operation specifies that a
    subset of a coordinate tuple is subject to a specific coordinate
    operation.

    The modifiedCoordinate property elements are an ordered sequence of
    positive integers defining the positions in a coordinate tuple of the
    coordinates affected by this pass-through operation. The
    AggregationAttributeGroup should be used to specify that the
    modifiedCoordinate elements are ordered.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
