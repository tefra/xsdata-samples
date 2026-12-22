from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.abstract_functional_service_request_structure import (
    AbstractFunctionalServiceRequestStructure,
)
from siri.models.estimated_timetable_detail_enumeration import (
    EstimatedTimetableDetailEnumeration,
)
from siri.models.extensions_1 import Extensions1
from siri.models.include_interchanges import IncludeInterchanges
from siri.models.include_journey_relations import IncludeJourneyRelations
from siri.models.include_train_formations import IncludeTrainFormations
from siri.models.include_translations import IncludeTranslations
from siri.models.line_direction_structure import LineDirectionStructure
from siri.models.operator_ref_structure import OperatorRefStructure
from siri.models.product_category_ref_structure import (
    ProductCategoryRefStructure,
)
from siri.models.stop_point_ref_structure import StopPointRefStructure
from siri.models.vehicle_modes_of_transport_enumeration import (
    VehicleModesOfTransportEnumeration,
)
from siri.models.version_ref_structure import VersionRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedTimetableRequestStructure(
    AbstractFunctionalServiceRequestStructure
):
    """
    Type for Type for Functional Service Request for Estimated Timetable.

    :ivar preview_interval: Forward duration for which journeys should
        be included. For subscriptions, this duration is a continuously
        rolling window from the present time. For immediate requests,
        this duration is measured from the time of the request.
    :ivar timetable_version_ref: Communicate only differences to the
        timetable specified by this version of the timetable.
    :ivar operator_ref: Filter the results to include journeys for only
        the specified OPERATORs.
    :ivar lines: Filter the results to include only VEHICLEs along the
        given LINEs.
    :ivar vehicle_mode: Filter the results to include only journeys of
        the specified VEHICLE MODE. (since SIRI 2.1)
    :ivar product_category_ref: Filter the results to include only
        journeys of the specified TYPE OF PRODUCT CATEGORY. (since SIRI
        2.1)
    :ivar stop_point_ref: Filter the results to include only journeys
        with a CALL at the specified STOP POINT. (since SIRI 2.1)
    :ivar language: Preferred languages in which to return text values.
    :ivar include_translations:
    :ivar include_interchanges:
    :ivar include_journey_relations:
    :ivar include_train_formations:
    :ivar estimated_timetable_detail_level: Level of detail to include
        in response. Default is 'normal'. (SIRI 2.0)
    :ivar extensions:
    :ivar version: Version number of request. Fixed
    """

    preview_interval: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "PreviewInterval",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_inclusive": XmlDuration("PT0S"),
        },
    )
    timetable_version_ref: VersionRefStructure | None = field(
        default=None,
        metadata={
            "name": "TimetableVersionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    operator_ref: list[OperatorRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    lines: EstimatedTimetableRequestStructure.Lines | None = field(
        default=None,
        metadata={
            "name": "Lines",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_mode: list[VehicleModesOfTransportEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "VehicleMode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    product_category_ref: list[ProductCategoryRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "ProductCategoryRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_point_ref: list[StopPointRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "StopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    language: list[str] = field(
        default_factory=list,
        metadata={
            "name": "Language",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "en",
        },
    )
    include_translations: IncludeTranslations | None = field(
        default=None,
        metadata={
            "name": "IncludeTranslations",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    include_interchanges: IncludeInterchanges | None = field(
        default=None,
        metadata={
            "name": "IncludeInterchanges",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    include_journey_relations: IncludeJourneyRelations | None = field(
        default=None,
        metadata={
            "name": "IncludeJourneyRelations",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    include_train_formations: IncludeTrainFormations | None = field(
        default=None,
        metadata={
            "name": "IncludeTrainFormations",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    estimated_timetable_detail_level: (
        EstimatedTimetableDetailEnumeration | None
    ) = field(
        default=None,
        metadata={
            "name": "EstimatedTimetableDetailLevel",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "calls",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class Lines:
        """
        :ivar line_direction: Include only vehicles along the given
            LINE.
        """

        line_direction: list[LineDirectionStructure] = field(
            default_factory=list,
            metadata={
                "name": "LineDirection",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )
