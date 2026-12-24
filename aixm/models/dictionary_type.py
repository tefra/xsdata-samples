from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from aixm.models.abstract_general_operation_parameter_property_type import (
    OperationParameterGroup,
)
from aixm.models.abstract_member_type import AbstractMemberType
from aixm.models.actuate_type import ActuateType
from aixm.models.affine_cs_1 import AffineCs1
from aixm.models.aggregation_type import AggregationType
from aixm.models.base_unit import BaseUnit
from aixm.models.cartesian_cs_1 import CartesianCs1
from aixm.models.conventional_unit import ConventionalUnit
from aixm.models.coordinate_operation_property_type import (
    ConcatenatedOperation,
    PassThroughOperation,
)
from aixm.models.coordinate_system_axis import CoordinateSystemAxis
from aixm.models.cylindrical_cs_1 import CylindricalCs1
from aixm.models.definition import Definition
from aixm.models.definition_proxy import DefinitionProxy
from aixm.models.definition_type import DefinitionType
from aixm.models.derived_unit import DerivedUnit
from aixm.models.ellipsoid_1 import Ellipsoid1
from aixm.models.ellipsoidal_cs_1 import EllipsoidalCs1
from aixm.models.indirect_entry import IndirectEntry
from aixm.models.linear_cs_1 import LinearCs1
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.oblique_cartesian_cs import ObliqueCartesianCs
from aixm.models.operation_method import OperationMethod
from aixm.models.operation_parameter_1 import OperationParameter1
from aixm.models.polar_cs_1 import PolarCs1
from aixm.models.prime_meridian_1 import PrimeMeridian1
from aixm.models.sc_crs_property_type import (
    CompoundCrs,
    Conversion1,
    DerivedCrs,
    EngineeringCrs,
    EngineeringDatum1,
    GeocentricCrs,
    GeodeticCrs,
    GeodeticDatum1,
    GeographicCrs,
    ImageCrs,
    ImageDatum1,
    ProjectedCrs,
    TemporalCrs,
    TemporalDatum1,
    VerticalCrs,
    VerticalDatum1,
)
from aixm.models.show_type import ShowType
from aixm.models.spherical_cs_1 import SphericalCs1
from aixm.models.temporal_cs import TemporalCs
from aixm.models.time_calendar import TimeCalendar
from aixm.models.time_clock import TimeClock
from aixm.models.time_coordinate_system import TimeCoordinateSystem
from aixm.models.time_cs_1 import TimeCs1
from aixm.models.time_ordinal_reference_system import (
    TimeOrdinalReferenceSystem,
)
from aixm.models.time_reference_system import TimeReferenceSystem
from aixm.models.transformation import Transformation
from aixm.models.type_type import TypeType
from aixm.models.unit_definition import UnitDefinition
from aixm.models.user_defined_cs_1 import UserDefinedCs1
from aixm.models.vertical_cs_1 import VerticalCs1

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DictionaryType(DefinitionType):
    definition_member_or_dictionary_entry_or_indirect_entry: list[
        DefinitionMember | DictionaryEntry | IndirectEntry
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "definitionMember",
                    "type": ForwardRef("DefinitionMember"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "dictionaryEntry",
                    "type": ForwardRef("DictionaryEntry"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "indirectEntry",
                    "type": IndirectEntry,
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
class DefinitionCollection(DictionaryType):
    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class Dictionary(DictionaryType):
    """
    Sets of definitions may be collected into dictionaries or collections.

    A gml:Dictionary is a non-abstract collection of definitions. The
    gml:Dictionary content model adds a list of gml:dictionaryEntry
    properties that contain or reference gml:Definition objects. A database
    handle (gml:id attribute) is required, in order that this collection
    may be referred to. The standard gml:identifier, gml:description,
    gml:descriptionReference and gml:name properties are available to
    reference or contain more information about this dictionary. The
    gml:description and gml:descriptionReference property elements may be
    used for a description of this dictionary. The derived gml:name element
    may be used for the name(s) of this dictionary. for remote definiton
    references gml:dictionaryEntry shall be used. If a Definition object
    contained within a Dictionary uses the descriptionReference property to
    refer to a remote definition, then this enables the inclusion of a
    remote definition in a local dictionary, giving a handle and identifier
    in the context of the local dictionary.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DictionaryEntryType(AbstractMemberType):
    choice: (
        DefinitionProxy
        | DefinitionCollection
        | TimeOrdinalReferenceSystem
        | TimeClock
        | TimeCalendar
        | TimeCoordinateSystem
        | TimeReferenceSystem
        | OperationParameterGroup
        | OperationParameter1
        | OperationMethod
        | ConcatenatedOperation
        | Transformation
        | Conversion1
        | PassThroughOperation
        | PrimeMeridian1
        | Ellipsoid1
        | TemporalDatum1
        | VerticalDatum1
        | ImageDatum1
        | EngineeringDatum1
        | GeodeticDatum1
        | ObliqueCartesianCs
        | TemporalCs
        | AffineCs1
        | CylindricalCs1
        | PolarCs1
        | SphericalCs1
        | UserDefinedCs1
        | LinearCs1
        | TimeCs1
        | VerticalCs1
        | CartesianCs1
        | EllipsoidalCs1
        | CoordinateSystemAxis
        | CompoundCrs
        | GeocentricCrs
        | GeographicCrs
        | TemporalCrs
        | ImageCrs
        | EngineeringCrs
        | VerticalCrs
        | GeodeticCrs
        | DerivedCrs
        | ProjectedCrs
        | ConventionalUnit
        | DerivedUnit
        | BaseUnit
        | UnitDefinition
        | Dictionary
        | Definition
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DefinitionProxy",
                    "type": DefinitionProxy,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DefinitionCollection",
                    "type": DefinitionCollection,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeOrdinalReferenceSystem",
                    "type": TimeOrdinalReferenceSystem,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeClock",
                    "type": TimeClock,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeCalendar",
                    "type": TimeCalendar,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeCoordinateSystem",
                    "type": TimeCoordinateSystem,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeReferenceSystem",
                    "type": TimeReferenceSystem,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "OperationParameterGroup",
                    "type": OperationParameterGroup,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "OperationParameter",
                    "type": OperationParameter1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "OperationMethod",
                    "type": OperationMethod,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ConcatenatedOperation",
                    "type": ConcatenatedOperation,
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
                    "type": PassThroughOperation,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "PrimeMeridian",
                    "type": PrimeMeridian1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Ellipsoid",
                    "type": Ellipsoid1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TemporalDatum",
                    "type": TemporalDatum1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "VerticalDatum",
                    "type": VerticalDatum1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ImageDatum",
                    "type": ImageDatum1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "EngineeringDatum",
                    "type": EngineeringDatum1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeodeticDatum",
                    "type": GeodeticDatum1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ObliqueCartesianCS",
                    "type": ObliqueCartesianCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TemporalCS",
                    "type": TemporalCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "AffineCS",
                    "type": AffineCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CylindricalCS",
                    "type": CylindricalCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "PolarCS",
                    "type": PolarCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "SphericalCS",
                    "type": SphericalCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "UserDefinedCS",
                    "type": UserDefinedCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "LinearCS",
                    "type": LinearCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TimeCS",
                    "type": TimeCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "VerticalCS",
                    "type": VerticalCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CartesianCS",
                    "type": CartesianCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "EllipsoidalCS",
                    "type": EllipsoidalCs1,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CoordinateSystemAxis",
                    "type": CoordinateSystemAxis,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CompoundCRS",
                    "type": CompoundCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeocentricCRS",
                    "type": GeocentricCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeographicCRS",
                    "type": GeographicCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TemporalCRS",
                    "type": TemporalCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ImageCRS",
                    "type": ImageCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "EngineeringCRS",
                    "type": EngineeringCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "VerticalCRS",
                    "type": VerticalCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeodeticCRS",
                    "type": GeodeticCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DerivedCRS",
                    "type": DerivedCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ProjectedCRS",
                    "type": ProjectedCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ConventionalUnit",
                    "type": ConventionalUnit,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DerivedUnit",
                    "type": DerivedUnit,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "BaseUnit",
                    "type": BaseUnit,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "UnitDefinition",
                    "type": UnitDefinition,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Dictionary",
                    "type": Dictionary,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "Definition",
                    "type": Definition,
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
class DefinitionMember(DictionaryEntryType):
    class Meta:
        name = "definitionMember"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DictionaryEntry(DictionaryEntryType):
    """
    This property element contains or refers to the definitions which are
    members of a dictionary.

    The content model follows the standard GML property pattern, so a
    gml:dictionaryEntry may either contain or refer to a single
    gml:Definition. Since gml:Dictionary is substitutable for
    gml:Definition, the content of an entry may itself be a lower level
    dictionary. Note that if the value is provided by reference, this
    definition does not carry a handle (gml:id) in this context, so does
    not allow external references to this specific definition in this
    context. When used in this way the referenced definition will usually
    be in a dictionary in the same XML document.
    """

    class Meta:
        name = "dictionaryEntry"
        namespace = "http://www.opengis.net/gml/3.2"
