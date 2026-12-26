from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from xsdata.models.datatype import XmlDateTime, XmlDuration

from siri.models.abstract_functional_service_request_structure import (
    AbstractFunctionalServiceRequestStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.include_translations import IncludeTranslations
from siri.models.line_direction_structure import LineDirectionStructure
from siri.models.line_ref import LineRef
from siri.models.operational_unit_ref_structure import (
    OperationalUnitRefStructure,
)
from siri.models.operator_ref_structure import OperatorRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionRequestStructure(AbstractFunctionalServiceRequestStructure):
    """
    Type for Functional Service Request for Control Action Service.

    :ivar preview_interval: Forward duration for which Visits should be
        included, that is, interval before predicted arrival at the stop
        for which to include Visits: only journeys which will arrive or
        depart within this time span will be returned.
    :ivar start_time: Start time for PreviewInterval. If absent, then
        current time is assumed.
    :ivar operator_ref: Filter the results to include only Stop Visits
        for VEHICLEs run by the specified OPERATOR.
    :ivar operational_unit_ref: OPERATIONAL UNIT responsible for
        managing services.
    :ivar network_ref: Reference to a NETWORK.
    :ivar line_ref_or_lines:
    :ivar include_driver_messages: Whether Driver Messages shall be
        included in the answer (default no)
    :ivar include_vehicle_detectings: Whether Vehicle Detecting shall be
        included in the answer (default no)
    :ivar language: Preferred languages in which to return text values.
    :ivar include_translations:
    :ivar include_situations: Whether any related SITUATIONs should be
        included in the ServiceDelivery. Default is 'false'. +SIRI v2.0
    :ivar maximum_number_of_control_actions: The maximum number of
        CONTROL ACTIONS elements to return in a given delivery. The most
        recent n Events within the look ahead window are included.
    :ivar extensions:
    :ivar version: Version number of request.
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
    start_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "StartTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    operator_ref: OperatorRefStructure | None = field(
        default=None,
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    operational_unit_ref: list[OperationalUnitRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "OperationalUnitRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    network_ref: OperatorRefStructure | None = field(
        default=None,
        metadata={
            "name": "NetworkRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    line_ref_or_lines: list[LineRef | ControlActionRequestStructure.Lines] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "LineRef",
                        "type": LineRef,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "Lines",
                        "type": ForwardRef(
                            "ControlActionRequestStructure.Lines"
                        ),
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
            },
        )
    )
    include_driver_messages: bool | None = field(
        default=None,
        metadata={
            "name": "IncludeDriverMessages",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    include_vehicle_detectings: bool | None = field(
        default=None,
        metadata={
            "name": "IncludeVehicleDetectings",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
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
    include_situations: bool | None = field(
        default=None,
        metadata={
            "name": "IncludeSituations",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    maximum_number_of_control_actions: int | None = field(
        default=None,
        metadata={
            "name": "MaximumNumberOfControlActions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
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
        :ivar line_direction: Filter the results to include only the
            given line. and direction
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
