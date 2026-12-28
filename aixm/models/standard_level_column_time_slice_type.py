from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_level_series_type import CodeLevelSeriesType
from aixm.models.code_rvsmtype import CodeRvsmtype
from aixm.models.note_property_type import NotePropertyType
from aixm.models.standard_level_property_type import StandardLevelPropertyType
from aixm.models.standard_level_table_property_type import (
    StandardLevelTablePropertyType,
)
from aixm.models.uom_distance_vertical_type_value import (
    UomDistanceVerticalTypeValue,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandardLevelColumnTimeSliceType(AbstractAixmtimeSliceType):
    series: CodeLevelSeriesType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    unit_of_measurement: str | UomDistanceVerticalTypeValue | None = field(
        default=None,
        metadata={
            "name": "unitOfMeasurement",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "pattern": r"^(?:OTHER(:([^\x00-#%-*,-/:;?@\[-\]_{}\x7f-\xa1\xab\xad\xb7\xbb\xbf\u2000-\u2043\u2045-\u2051\u2053-\u206f\u3000-\u3003\u3008-\u3011\u3014-\u301f]|_){1,58})?)$",
            "nillable": True,
        },
    )
    separation: CodeRvsmtype | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    level: list[StandardLevelPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    level_table: StandardLevelTablePropertyType | None = field(
        default=None,
        metadata={
            "name": "levelTable",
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
    extension: list[StandardLevelColumnTimeSliceType.Extension] = field(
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
