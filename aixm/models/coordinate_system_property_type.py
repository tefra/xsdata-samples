from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.actuate_type import ActuateType
from aixm.models.affine_cs_1 import AffineCs1
from aixm.models.cartesian_cs_1 import CartesianCs1
from aixm.models.cylindrical_cs_1 import CylindricalCs1
from aixm.models.ellipsoidal_cs_1 import EllipsoidalCs1
from aixm.models.linear_cs_1 import LinearCs1
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.oblique_cartesian_cs import ObliqueCartesianCs
from aixm.models.polar_cs_1 import PolarCs1
from aixm.models.show_type import ShowType
from aixm.models.spherical_cs_1 import SphericalCs1
from aixm.models.temporal_cs import TemporalCs
from aixm.models.time_cs_1 import TimeCs1
from aixm.models.type_type import TypeType
from aixm.models.user_defined_cs_1 import UserDefinedCs1
from aixm.models.vertical_cs_1 import VerticalCs1

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CoordinateSystemPropertyType:
    """
    gml:CoordinateSystemPropertyType is a property type for association
    roles to a coordinate system, either referencing or containing the
    definition of that coordinate system.
    """

    choice: (
        ObliqueCartesianCs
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
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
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
