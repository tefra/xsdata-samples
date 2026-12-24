from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, ForwardRef

from aixm.models.abstract_general_parameter_value_property_type import (
    IncludesValue,
    ParameterValue2,
    UsesValue,
)
from aixm.models.abstract_object_type import AbstractObjectType
from aixm.models.actuate_type import ActuateType
from aixm.models.affine_cs_2 import AffineCs2
from aixm.models.aggregation_type import AggregationType
from aixm.models.anchor_definition import AnchorDefinition
from aixm.models.anchor_point import AnchorPoint
from aixm.models.cartesian_cs_2 import CartesianCs2
from aixm.models.character_string_property_type import (
    CharacterStringPropertyType,
)
from aixm.models.coordinate_operation_accuracy import (
    CoordinateOperationAccuracy,
)
from aixm.models.coordinate_system import CoordinateSystem
from aixm.models.cylindrical_cs_2 import CylindricalCs2
from aixm.models.derived_crstype import DerivedCrstype
from aixm.models.ellipsoid_2 import Ellipsoid2
from aixm.models.ellipsoidal_cs_2 import EllipsoidalCs2
from aixm.models.ex_geographic_extent_property_type import (
    ExGeographicExtentPropertyType,
)
from aixm.models.ex_temporal_extent_property_type import (
    ExTemporalExtentPropertyType,
)
from aixm.models.identified_object_type import IdentifiedObjectType
from aixm.models.linear_cs_2 import LinearCs2
from aixm.models.method import Method
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.operation_version import OperationVersion
from aixm.models.origin import Origin
from aixm.models.pixel_in_cell import PixelInCell
from aixm.models.polar_cs_2 import PolarCs2
from aixm.models.prime_meridian_2 import PrimeMeridian2
from aixm.models.real_property_type import RealPropertyType
from aixm.models.realization_epoch import RealizationEpoch
from aixm.models.scope import Scope
from aixm.models.show_type import ShowType
from aixm.models.spherical_cs_2 import SphericalCs2
from aixm.models.time_cs_2 import TimeCs2
from aixm.models.type_type import TypeType
from aixm.models.user_defined_cs_2 import UserDefinedCs2
from aixm.models.uses_affine_cs import UsesAffineCs
from aixm.models.uses_cartesian_cs import UsesCartesianCs
from aixm.models.uses_cs import UsesCs
from aixm.models.uses_ellipsoid import UsesEllipsoid
from aixm.models.uses_ellipsoidal_cs import UsesEllipsoidalCs
from aixm.models.uses_method import UsesMethod
from aixm.models.uses_oblique_cartesian_cs import UsesObliqueCartesianCs
from aixm.models.uses_prime_meridian import UsesPrimeMeridian
from aixm.models.uses_spherical_cs import UsesSphericalCs
from aixm.models.uses_temporal_cs import UsesTemporalCs
from aixm.models.uses_time_cs import UsesTimeCs
from aixm.models.uses_vertical_cs import UsesVerticalCs
from aixm.models.vertical_cs_2 import VerticalCs2


@dataclass(kw_only=True)
class ScCrsPropertyType:
    class Meta:
        name = "SC_CRS_PropertyType"
        target_namespace = "http://www.isotc211.org/2005/gsr"

    choice: (
        CompoundCrs
        | GeocentricCrs
        | GeographicCrs
        | TemporalCrs
        | ImageCrs
        | EngineeringCrs
        | VerticalCrs
        | GeodeticCrs
        | DerivedCrs
        | ProjectedCrs
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "CompoundCRS",
                    "type": ForwardRef("CompoundCrs"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeocentricCRS",
                    "type": ForwardRef("GeocentricCrs"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeographicCRS",
                    "type": ForwardRef("GeographicCrs"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "TemporalCRS",
                    "type": ForwardRef("TemporalCrs"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ImageCRS",
                    "type": ForwardRef("ImageCrs"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "EngineeringCRS",
                    "type": ForwardRef("EngineeringCrs"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "VerticalCRS",
                    "type": ForwardRef("VerticalCrs"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GeodeticCRS",
                    "type": ForwardRef("GeodeticCrs"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "DerivedCRS",
                    "type": ForwardRef("DerivedCrs"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ProjectedCRS",
                    "type": ForwardRef("ProjectedCrs"),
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
    uuidref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "namespace": "http://www.isotc211.org/2005/gco",
            "pattern": r"other:\w{2,}",
        },
    )


@dataclass(kw_only=True)
class ExVerticalExtentType(AbstractObjectType):
    """
    Vertical domain of dataset.
    """

    class Meta:
        name = "EX_VerticalExtent_Type"
        target_namespace = "http://www.isotc211.org/2005/gmd"

    minimum_value: RealPropertyType = field(
        metadata={
            "name": "minimumValue",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    maximum_value: RealPropertyType = field(
        metadata={
            "name": "maximumValue",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    vertical_crs: ScCrsPropertyType = field(
        metadata={
            "name": "verticalCRS",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )


@dataclass(kw_only=True)
class ExVerticalExtent(ExVerticalExtentType):
    class Meta:
        name = "EX_VerticalExtent"
        namespace = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class ExVerticalExtentPropertyType:
    class Meta:
        name = "EX_VerticalExtent_PropertyType"
        target_namespace = "http://www.isotc211.org/2005/gmd"

    ex_vertical_extent: ExVerticalExtent | None = field(
        default=None,
        metadata={
            "name": "EX_VerticalExtent",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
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
    uuidref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "namespace": "http://www.isotc211.org/2005/gco",
            "pattern": r"other:\w{2,}",
        },
    )


@dataclass(kw_only=True)
class ExExtentType(AbstractObjectType):
    """
    Information about spatial, vertical, and temporal extent.
    """

    class Meta:
        name = "EX_Extent_Type"
        target_namespace = "http://www.isotc211.org/2005/gmd"

    description: CharacterStringPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
    geographic_element: list[ExGeographicExtentPropertyType] = field(
        default_factory=list,
        metadata={
            "name": "geographicElement",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
    temporal_element: list[ExTemporalExtentPropertyType] = field(
        default_factory=list,
        metadata={
            "name": "temporalElement",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
    vertical_element: list[ExVerticalExtentPropertyType] = field(
        default_factory=list,
        metadata={
            "name": "verticalElement",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )


@dataclass(kw_only=True)
class ExExtent(ExExtentType):
    class Meta:
        name = "EX_Extent"
        namespace = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DomainOfValidity:
    """
    The gml:domainOfValidity property implements an association role to an
    EX_Extent object as encoded in ISO/TS 19139, either referencing or
    containing the definition of that extent.
    """

    class Meta:
        name = "domainOfValidity"
        namespace = "http://www.opengis.net/gml/3.2"

    ex_extent: ExExtent | None = field(
        default=None,
        metadata={
            "name": "EX_Extent",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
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
class AbstractCrstype(IdentifiedObjectType):
    class Meta:
        name = "AbstractCRSType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    domain_of_validity: list[DomainOfValidity] = field(
        default_factory=list,
        metadata={
            "name": "domainOfValidity",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    scope: list[Scope] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class AbstractDatumType(IdentifiedObjectType):
    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    domain_of_validity: DomainOfValidity | None = field(
        default=None,
        metadata={
            "name": "domainOfValidity",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    scope: list[Scope] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
            "min_occurs": 1,
        },
    )
    anchor_point_or_anchor_definition: (
        AnchorPoint | AnchorDefinition | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "anchorPoint",
                    "type": AnchorPoint,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "anchorDefinition",
                    "type": AnchorDefinition,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    realization_epoch: RealizationEpoch | None = field(
        default=None,
        metadata={
            "name": "realizationEpoch",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )


@dataclass(kw_only=True)
class EngineeringDatumType(AbstractDatumType):
    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GeodeticDatumType(AbstractDatumType):
    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    uses_prime_meridian_or_prime_meridian: (
        UsesPrimeMeridian | PrimeMeridian2 | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesPrimeMeridian",
                    "type": UsesPrimeMeridian,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "primeMeridian",
                    "type": PrimeMeridian2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    uses_ellipsoid_or_ellipsoid: UsesEllipsoid | Ellipsoid2 | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesEllipsoid",
                    "type": UsesEllipsoid,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ellipsoid",
                    "type": Ellipsoid2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class ImageDatumType(AbstractDatumType):
    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    pixel_in_cell: PixelInCell = field(
        metadata={
            "name": "pixelInCell",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )


@dataclass(kw_only=True)
class TemporalDatumBaseType(AbstractDatumType):
    """
    The TemporalDatumBaseType partially defines the origin of a temporal
    coordinate reference system.

    This type restricts the AbstractDatumType to remove the
    "anchorDefinition" and "realizationEpoch" elements.
    """

    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    anchor_point_or_anchor_definition: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    realization_epoch: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )


@dataclass(kw_only=True)
class VerticalDatumType(AbstractDatumType):
    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class EngineeringDatum1(EngineeringDatumType):
    """
    gml:EngineeringDatum defines the origin of an engineering coordinate
    reference system, and is used in a region around that origin.

    This origin may be fixed with respect to the earth (such as a defined
    point at a construction site), or be a defined point on a moving
    vehicle (such as on a ship or satellite).
    """

    class Meta:
        name = "EngineeringDatum"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GeodeticDatum1(GeodeticDatumType):
    """
    gml:GeodeticDatum is a geodetic datum defines the precise location and
    orientation in 3-dimensional space of a defined ellipsoid (or sphere),
    or of a Cartesian coordinate system centered in this ellipsoid (or
    sphere).
    """

    class Meta:
        name = "GeodeticDatum"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ImageDatum1(ImageDatumType):
    """
    gml:ImageDatum defines the origin of an image coordinate reference
    system, and is used in a local context only.

    For an image datum, the anchor definition is usually either the centre
    of the image or the corner of the image. For more information, see ISO
    19111 B.3.5.
    """

    class Meta:
        name = "ImageDatum"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TemporalDatumType(TemporalDatumBaseType):
    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    origin: Origin = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )


@dataclass(kw_only=True)
class VerticalDatum1(VerticalDatumType):
    """
    gml:VerticalDatum is a textual description and/or a set of parameters
    identifying a particular reference level surface used as a zero-height
    surface, including its position with respect to the Earth for any of
    the height types recognized by this International Standard.
    """

    class Meta:
        name = "VerticalDatum"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class EngineeringDatumPropertyType:
    """
    gml:EngineeringDatumPropertyType is a property type for association
    roles to an engineering datum, either referencing or containing the
    definition of that datum.
    """

    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    engineering_datum: EngineeringDatum1 | None = field(
        default=None,
        metadata={
            "name": "EngineeringDatum",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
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
class GeodeticDatumPropertyType:
    """
    gml:GeodeticDatumPropertyType is a property type for association roles
    to a geodetic datum, either referencing or containing the definition of
    that datum.
    """

    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    geodetic_datum: GeodeticDatum1 | None = field(
        default=None,
        metadata={
            "name": "GeodeticDatum",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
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
class ImageDatumPropertyType:
    """
    gml:ImageDatumPropertyType is a property type for association roles to
    an image datum, either referencing or containing the definition of that
    datum.
    """

    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    image_datum: ImageDatum1 | None = field(
        default=None,
        metadata={
            "name": "ImageDatum",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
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
class TemporalDatum1(TemporalDatumType):
    """
    A gml:TemporalDatum defines the origin of a Temporal Reference System.

    This type omits the "anchorDefinition" and "realizationEpoch" elements
    and adds the "origin" element with the dateTime type.
    """

    class Meta:
        name = "TemporalDatum"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class VerticalDatumPropertyType:
    """
    gml:VerticalDatumPropertyType is property type for association roles to
    a vertical datum, either referencing or containing the definition of
    that datum.
    """

    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    vertical_datum: VerticalDatum1 | None = field(
        default=None,
        metadata={
            "name": "VerticalDatum",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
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
class TemporalDatumPropertyType:
    """
    gml:TemporalDatumPropertyType is a property type for association roles
    to a temporal datum, either referencing or containing the definition of
    that datum.
    """

    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    temporal_datum: TemporalDatum1 | None = field(
        default=None,
        metadata={
            "name": "TemporalDatum",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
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
class EngineeringDatum2(EngineeringDatumPropertyType):
    """
    gml:engineeringDatum is an association role to the engineering datum
    used by this CRS.
    """

    class Meta:
        name = "engineeringDatum"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GeodeticDatum2(GeodeticDatumPropertyType):
    """
    gml:geodeticDatum is an association role to the geodetic datum used by
    this CRS.
    """

    class Meta:
        name = "geodeticDatum"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ImageDatum2(ImageDatumPropertyType):
    """
    gml:imageDatum is an association role to the image datum used by this
    CRS.
    """

    class Meta:
        name = "imageDatum"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class UsesEngineeringDatum(EngineeringDatumPropertyType):
    class Meta:
        name = "usesEngineeringDatum"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class UsesGeodeticDatum(GeodeticDatumPropertyType):
    class Meta:
        name = "usesGeodeticDatum"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class UsesImageDatum(ImageDatumPropertyType):
    class Meta:
        name = "usesImageDatum"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class UsesVerticalDatum(VerticalDatumPropertyType):
    class Meta:
        name = "usesVerticalDatum"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class VerticalDatum2(VerticalDatumPropertyType):
    """
    gml:verticalDatum is an association role to the vertical datum used by
    this CRS.
    """

    class Meta:
        name = "verticalDatum"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class EngineeringCrstype(AbstractCrstype):
    class Meta:
        name = "EngineeringCRSType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    choice: (
        UsesAffineCs
        | AffineCs2
        | UsesCartesianCs
        | CartesianCs2
        | CylindricalCs2
        | LinearCs2
        | PolarCs2
        | UsesSphericalCs
        | SphericalCs2
        | UserDefinedCs2
        | UsesCs
        | CoordinateSystem
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesAffineCS",
                    "type": UsesAffineCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "affineCS",
                    "type": AffineCs2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "usesCartesianCS",
                    "type": UsesCartesianCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "cartesianCS",
                    "type": CartesianCs2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "cylindricalCS",
                    "type": CylindricalCs2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "linearCS",
                    "type": LinearCs2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "polarCS",
                    "type": PolarCs2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "usesSphericalCS",
                    "type": UsesSphericalCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "sphericalCS",
                    "type": SphericalCs2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "userDefinedCS",
                    "type": UserDefinedCs2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "usesCS",
                    "type": UsesCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "coordinateSystem",
                    "type": CoordinateSystem,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    uses_engineering_datum_or_engineering_datum: (
        UsesEngineeringDatum | EngineeringDatum2 | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesEngineeringDatum",
                    "type": UsesEngineeringDatum,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "engineeringDatum",
                    "type": EngineeringDatum2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class GeocentricCrstype(AbstractCrstype):
    class Meta:
        name = "GeocentricCRSType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    uses_cartesian_cs_or_uses_spherical_cs: (
        UsesCartesianCs | UsesSphericalCs | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesCartesianCS",
                    "type": UsesCartesianCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "usesSphericalCS",
                    "type": UsesSphericalCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    uses_geodetic_datum: UsesGeodeticDatum = field(
        metadata={
            "name": "usesGeodeticDatum",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )


@dataclass(kw_only=True)
class GeodeticCrstype(AbstractCrstype):
    """
    gml:GeodeticCRS is a coordinate reference system based on a geodetic
    datum.
    """

    class Meta:
        name = "GeodeticCRSType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    choice: (
        UsesEllipsoidalCs
        | EllipsoidalCs2
        | UsesCartesianCs
        | CartesianCs2
        | UsesSphericalCs
        | SphericalCs2
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesEllipsoidalCS",
                    "type": UsesEllipsoidalCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ellipsoidalCS",
                    "type": EllipsoidalCs2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "usesCartesianCS",
                    "type": UsesCartesianCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "cartesianCS",
                    "type": CartesianCs2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "usesSphericalCS",
                    "type": UsesSphericalCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "sphericalCS",
                    "type": SphericalCs2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    uses_geodetic_datum_or_geodetic_datum: (
        UsesGeodeticDatum | GeodeticDatum2 | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesGeodeticDatum",
                    "type": UsesGeodeticDatum,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "geodeticDatum",
                    "type": GeodeticDatum2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class GeographicCrstype(AbstractCrstype):
    class Meta:
        name = "GeographicCRSType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    uses_ellipsoidal_cs: UsesEllipsoidalCs = field(
        metadata={
            "name": "usesEllipsoidalCS",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    uses_geodetic_datum: UsesGeodeticDatum = field(
        metadata={
            "name": "usesGeodeticDatum",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )


@dataclass(kw_only=True)
class ImageCrstype(AbstractCrstype):
    class Meta:
        name = "ImageCRSType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    choice: (
        UsesCartesianCs
        | CartesianCs2
        | UsesAffineCs
        | AffineCs2
        | UsesObliqueCartesianCs
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesCartesianCS",
                    "type": UsesCartesianCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "cartesianCS",
                    "type": CartesianCs2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "usesAffineCS",
                    "type": UsesAffineCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "affineCS",
                    "type": AffineCs2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "usesObliqueCartesianCS",
                    "type": UsesObliqueCartesianCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    uses_image_datum_or_image_datum: UsesImageDatum | ImageDatum2 | None = (
        field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "usesImageDatum",
                        "type": UsesImageDatum,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                    {
                        "name": "imageDatum",
                        "type": ImageDatum2,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                ),
            },
        )
    )


@dataclass(kw_only=True)
class VerticalCrstype(AbstractCrstype):
    class Meta:
        name = "VerticalCRSType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    uses_vertical_cs_or_vertical_cs: UsesVerticalCs | VerticalCs2 | None = (
        field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "usesVerticalCS",
                        "type": UsesVerticalCs,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                    {
                        "name": "verticalCS",
                        "type": VerticalCs2,
                        "namespace": "http://www.opengis.net/gml/3.2",
                    },
                ),
            },
        )
    )
    uses_vertical_datum_or_vertical_datum: (
        UsesVerticalDatum | VerticalDatum2 | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesVerticalDatum",
                    "type": UsesVerticalDatum,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "verticalDatum",
                    "type": VerticalDatum2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class TemporalDatum2(TemporalDatumPropertyType):
    """
    gml:temporalDatum is an association role to the temporal datum used by
    this CRS.
    """

    class Meta:
        name = "temporalDatum"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class UsesTemporalDatum(TemporalDatumPropertyType):
    class Meta:
        name = "usesTemporalDatum"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class EngineeringCrs(EngineeringCrstype):
    """
    gml:EngineeringCRS is a contextually local coordinate reference system
    which can be divided into two broad categories: - earth-fixed systems
    applied to engineering activities on or near the surface of the earth;
    - CRSs on moving platforms such as road vehicles, vessels, aircraft, or
    spacecraft, see ISO 19111 8.3.
    """

    class Meta:
        name = "EngineeringCRS"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GeocentricCrs(GeocentricCrstype):
    class Meta:
        name = "GeocentricCRS"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GeodeticCrs(GeodeticCrstype):
    class Meta:
        name = "GeodeticCRS"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GeographicCrs(GeographicCrstype):
    class Meta:
        name = "GeographicCRS"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ImageCrs(ImageCrstype):
    """
    gml:ImageCRS is an engineering coordinate reference system applied to
    locations in images.

    Image coordinate reference systems are treated as a separate sub-type
    because the definition of the associated image datum contains two
    attributes not relevant to other engineering datums.
    """

    class Meta:
        name = "ImageCRS"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TemporalCrstype(AbstractCrstype):
    class Meta:
        name = "TemporalCRSType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    uses_time_cs_or_time_cs_or_uses_temporal_cs: (
        UsesTimeCs | TimeCs2 | UsesTemporalCs | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesTimeCS",
                    "type": UsesTimeCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "timeCS",
                    "type": TimeCs2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "usesTemporalCS",
                    "type": UsesTemporalCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    uses_temporal_datum_or_temporal_datum: (
        UsesTemporalDatum | TemporalDatum2 | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesTemporalDatum",
                    "type": UsesTemporalDatum,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "temporalDatum",
                    "type": TemporalDatum2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class VerticalCrs(VerticalCrstype):
    """
    gml:VerticalCRS is a 1D coordinate reference system used for recording
    heights or depths.

    Vertical CRSs make use of the direction of gravity to define the
    concept of height or depth, but the relationship with gravity may not
    be straightforward. By implication, ellipsoidal heights (h) cannot be
    captured in a vertical coordinate reference system. Ellipsoidal heights
    cannot exist independently, but only as an inseparable part of a 3D
    coordinate tuple defined in a geographic 3D coordinate reference
    system.
    """

    class Meta:
        name = "VerticalCRS"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GeodeticCrspropertyType:
    """
    gml:GeodeticCRSPropertyType is a property type for association roles to
    a geodetic coordinate reference system, either referencing or
    containing the definition of that reference system.
    """

    class Meta:
        name = "GeodeticCRSPropertyType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    geodetic_crs: GeodeticCrs | None = field(
        default=None,
        metadata={
            "name": "GeodeticCRS",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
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
class GeographicCrspropertyType:
    class Meta:
        name = "GeographicCRSPropertyType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    geographic_crs: GeographicCrs | None = field(
        default=None,
        metadata={
            "name": "GeographicCRS",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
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
class TemporalCrs(TemporalCrstype):
    """
    gml:TemporalCRS is a 1D coordinate reference system used for the
    recording of time.
    """

    class Meta:
        name = "TemporalCRS"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CrspropertyType:
    """
    gml:CRSPropertyType is a property type for association roles to a CRS
    abstract coordinate reference system, either referencing or containing
    the definition of that CRS.
    """

    class Meta:
        name = "CRSPropertyType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    choice: (
        CompoundCrs
        | GeocentricCrs
        | GeographicCrs
        | TemporalCrs
        | ImageCrs
        | EngineeringCrs
        | VerticalCrs
        | GeodeticCrs
        | DerivedCrs
        | ProjectedCrs
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "CompoundCRS",
                    "type": ForwardRef("CompoundCrs"),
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
                    "type": ForwardRef("DerivedCrs"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ProjectedCRS",
                    "type": ForwardRef("ProjectedCrs"),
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
class BaseGeodeticCrs(GeodeticCrspropertyType):
    """
    gml:baseGeodeticCRS is an association role to the geodetic coordinate
    reference system used by this projected CRS.
    """

    class Meta:
        name = "baseGeodeticCRS"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class BaseGeographicCrs(GeographicCrspropertyType):
    class Meta:
        name = "baseGeographicCRS"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class SourceCrs(CrspropertyType):
    """
    gml:sourceCRS is an association role to the source CRS (coordinate
    reference system) of this coordinate operation.
    """

    class Meta:
        name = "sourceCRS"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TargetCrs(CrspropertyType):
    """
    gml:targetCRS is an association role to the target CRS (coordinate
    reference system) of this coordinate operation.
    """

    class Meta:
        name = "targetCRS"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractCoordinateOperationType(IdentifiedObjectType):
    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    domain_of_validity: DomainOfValidity | None = field(
        default=None,
        metadata={
            "name": "domainOfValidity",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    scope: list[Scope] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
            "min_occurs": 1,
        },
    )
    operation_version: OperationVersion | None = field(
        default=None,
        metadata={
            "name": "operationVersion",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    coordinate_operation_accuracy: list[CoordinateOperationAccuracy] = field(
        default_factory=list,
        metadata={
            "name": "coordinateOperationAccuracy",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    source_crs: SourceCrs | None = field(
        default=None,
        metadata={
            "name": "sourceCRS",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    target_crs: TargetCrs | None = field(
        default=None,
        metadata={
            "name": "targetCRS",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )


@dataclass(kw_only=True)
class AbstractGeneralConversionType(AbstractCoordinateOperationType):
    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    operation_version: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    source_crs: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    target_crs: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )


@dataclass(kw_only=True)
class ConversionType(AbstractGeneralConversionType):
    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    uses_method_or_method: UsesMethod | Method | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesMethod",
                    "type": UsesMethod,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "method",
                    "type": Method,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    includes_value_or_uses_value_or_parameter_value: list[
        IncludesValue | UsesValue | ParameterValue2
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "includesValue",
                    "type": IncludesValue,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "usesValue",
                    "type": UsesValue,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "parameterValue",
                    "type": ParameterValue2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class Conversion1(ConversionType):
    """
    gml:Conversion is a concrete operation on coordinates that does not
    include any change of Datum.

    The best-known example of a coordinate conversion is a map projection.
    The parameters describing coordinate conversions are defined rather
    than empirically derived. Note that some conversions have no
    parameters. This concrete complex type can be used without using a GML
    Application Schema that defines operation-method-specialized element
    names and contents, especially for methods with only one Conversion
    instance. The usesValue property elements are an unordered list of
    composition associations to the set of parameter values used by this
    conversion operation.
    """

    class Meta:
        name = "Conversion"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class GeneralConversionPropertyType:
    """
    gml:GeneralConversionPropertyType is a property type for association
    roles to a general conversion, either referencing or containing the
    definition of that conversion.
    """

    class Meta:
        target_namespace = "http://www.opengis.net/gml/3.2"

    conversion: Conversion1 | None = field(
        default=None,
        metadata={
            "name": "Conversion",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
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
class Conversion2(GeneralConversionPropertyType):
    """
    gml:conversion is an association role to the coordinate conversion used
    to define the derived CRS.
    """

    class Meta:
        name = "conversion"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DefinedByConversion(GeneralConversionPropertyType):
    class Meta:
        name = "definedByConversion"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractGeneralDerivedCrstype(AbstractCrstype):
    class Meta:
        name = "AbstractGeneralDerivedCRSType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    defined_by_conversion_or_conversion: (
        DefinedByConversion | Conversion2 | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "definedByConversion",
                    "type": DefinedByConversion,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "conversion",
                    "type": Conversion2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class ProjectedCrstype(AbstractGeneralDerivedCrstype):
    class Meta:
        name = "ProjectedCRSType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    base_geodetic_crs_or_base_geographic_crs: (
        BaseGeodeticCrs | BaseGeographicCrs | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "baseGeodeticCRS",
                    "type": BaseGeodeticCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "baseGeographicCRS",
                    "type": BaseGeographicCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    uses_cartesian_cs_or_cartesian_cs: (
        UsesCartesianCs | CartesianCs2 | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesCartesianCS",
                    "type": UsesCartesianCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "cartesianCS",
                    "type": CartesianCs2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class ProjectedCrs(ProjectedCrstype):
    """
    gml:ProjectedCRS is a 2D coordinate reference system used to
    approximate the shape of the earth on a planar surface, but in such a
    way that the distortion that is inherent to the approximation is
    carefully controlled and known.

    Distortion correction is commonly applied to calculated bearings and
    distances to produce values that are a close match to actual field
    values.
    """

    class Meta:
        name = "ProjectedCRS"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class SingleCrspropertyType:
    """
    gml:SingleCRSPropertyType is a property type for association roles to a
    single coordinate reference system, either referencing or containing
    the definition of that coordinate reference system.
    """

    class Meta:
        name = "SingleCRSPropertyType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    choice: (
        GeocentricCrs
        | GeographicCrs
        | TemporalCrs
        | ImageCrs
        | EngineeringCrs
        | VerticalCrs
        | GeodeticCrs
        | DerivedCrs
        | ProjectedCrs
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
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
                    "type": ForwardRef("DerivedCrs"),
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "ProjectedCRS",
                    "type": ProjectedCrs,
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
class BaseCrs(SingleCrspropertyType):
    """
    gml:baseCRS is an association role to the coordinate reference system
    used by this derived CRS.
    """

    class Meta:
        name = "baseCRS"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ComponentReferenceSystem(SingleCrspropertyType):
    """
    The gml:componentReferenceSystem elements are an ordered sequence of
    associations to all the component coordinate reference systems included
    in this compound coordinate reference system.

    The gml:AggregationAttributeGroup should be used to specify that the
    gml:componentReferenceSystem properties are ordered.
    """

    class Meta:
        name = "componentReferenceSystem"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class IncludesSingleCrs(SingleCrspropertyType):
    class Meta:
        name = "includesSingleCRS"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CompoundCrstype(AbstractCrstype):
    class Meta:
        name = "CompoundCRSType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    includes_single_crs_or_component_reference_system: list[
        IncludesSingleCrs | ComponentReferenceSystem
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "includesSingleCRS",
                    "type": IncludesSingleCrs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "componentReferenceSystem",
                    "type": ComponentReferenceSystem,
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
class DerivedCrstype1(AbstractGeneralDerivedCrstype):
    class Meta:
        name = "DerivedCRSType"
        target_namespace = "http://www.opengis.net/gml/3.2"

    base_crs: BaseCrs = field(
        metadata={
            "name": "baseCRS",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    derived_crstype: DerivedCrstype = field(
        metadata={
            "name": "derivedCRSType",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    uses_cs_or_coordinate_system: UsesCs | CoordinateSystem | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "usesCS",
                    "type": UsesCs,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "coordinateSystem",
                    "type": CoordinateSystem,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class CompoundCrs(CompoundCrstype):
    """
    gml:CompundCRS is a coordinate reference system describing the position
    of points through two or more independent coordinate reference systems.

    It is associated with a non-repeating sequence of two or more instances
    of SingleCRS.
    """

    class Meta:
        name = "CompoundCRS"
        namespace = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DerivedCrs(DerivedCrstype1):
    """
    gml:DerivedCRS is a single coordinate reference system that is defined
    by its coordinate conversion from another single coordinate reference
    system known as the base CRS.

    The base CRS can be a projected coordinate reference system, if this
    DerivedCRS is used for a georectified grid coverage as described in ISO
    19123, Clause 8.
    """

    class Meta:
        name = "DerivedCRS"
        namespace = "http://www.opengis.net/gml/3.2"
