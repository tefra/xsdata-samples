from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from aixm.models.abstract_curve_segment_type import AbstractCurveSegmentType
from aixm.models.affine_placement import AffinePlacement
from aixm.models.curve_interpolation_type import CurveInterpolationType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ClothoidType(AbstractCurveSegmentType):
    ref_location: ClothoidType.RefLocation = field(
        metadata={
            "name": "refLocation",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    scale_factor: Decimal = field(
        metadata={
            "name": "scaleFactor",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    start_parameter: float = field(
        metadata={
            "name": "startParameter",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    end_parameter: float = field(
        metadata={
            "name": "endParameter",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    interpolation: CurveInterpolationType = field(
        init=False,
        default=CurveInterpolationType.CLOTHOID,
        metadata={
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class RefLocation:
        affine_placement: AffinePlacement = field(
            metadata={
                "name": "AffinePlacement",
                "type": "Element",
                "namespace": "http://www.opengis.net/gml/3.2",
            }
        )
