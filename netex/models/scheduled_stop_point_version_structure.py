from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)
from .country_ref import CountryRef
from .external_object_ref_structure import ExternalObjectRefStructure
from .multilingual_string import MultilingualString
from .presentation_structure import PresentationStructure
from .private_code import PrivateCode
from .private_code_structure import PrivateCodeStructure
from .public_code_structure import PublicCodeStructure
from .request_method_type_enumeration import RequestMethodTypeEnumeration
from .stop_area_refs_rel_structure import StopAreaRefsRelStructure
from .stop_type_enumeration import StopTypeEnumeration
from .tariff_zone_refs_rel_structure import TariffZoneRefsRelStructure
from .timing_point_version_structure import TimingPointVersionStructure
from .topographic_place_ref import TopographicPlaceRef
from .topographic_place_view import TopographicPlaceView

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ScheduledStopPointVersionStructure(TimingPointVersionStructure):
    """
    Type for SCHEDULED STOP POINT restricts id.

    Attributes:
        stop_areas: Whether by default a passenger can alight at
            SCHEDULED STOP POINT.
        tariff_zones: TARIFF ZONEs for SCHEDULED STOP POINT.
        short_name: Short Name of SCHEDULED STOP POINT.
        name_suffix: Optional suffix for Name of SCHEDULED STOP POINT.
        description: Further description of SCHEDULED STOP POINT.
        label: Label of SCHEDULED STOP POINT.
        short_stop_code: An alternative short code that t identifies the
            STOP POINT.
        public_code: A PUBLIC code that uniquely identifies the STOP
            POINT.
        private_code: DEPRECATED - use privateCodes. -v2.0
        external_stop_point_ref: An alternative code that uniquely
            identifies the STOP POINT. Specifically for use in AVMS
            systems that require an alias, introduced for VDV
            compatibility. DEPRECATED - use privateCodes. -v2.0
        url: URL for SCHEDULED STOP POINT.
        stop_type: Categorisation of SCHEDULED STOP POINT.
        compass_bearing: Heading of STOP relative to street. Degrees
            from North. This should be considered as a derived value
            that can be used for presentation purposes when information
            about the physical stop is not available. . The definitive
            value is the compass bearing found on the QUAY (i.e.
            physical stop) to which a SCHEDULED STOP POINT is assigned.
        presentation: Presentation values to use when rendering STOP
            POINT such as a colour. and font.
        vehicle_modes: PUBLIC TRANSPORT MODEs of STOP POINT.
        for_alighting: Default for whether SCHEDULED STOP POINT may be
            used for alighting. May be overridden on specific services.
        for_boarding: Default for whether SCHEDULED STOP POINT may be
            used for boarding. May be overridden on specific services.
        request_stop: Whether stop is by default a request stop in the
            timetable. May be overridden in specific SERVICE PATTERNs.
        request_method_type: Method of request stop. Default is
            noneRequired. DEPRECATED: USE BoardingRquestMethod OR
            AlightingRequestMethod INSTEAD. -v2.0
        boarding_request_method: Methods to Request Stop for boarding in
            this particular service pattern; Default is noneRequired.
            +v2.0
        alighting_request_method: Methods to Request Stop for alighting
            in this particular service pattern; Default is noneRequired.
            +v2.0
        country_ref:
        topographic_place_ref_or_topographic_place_view:
        at_centre: Whether STOP POINT can be considered as being at the
            centre of a TOPOGRAPHIC PLACE. Default is false.
    """

    class Meta:
        name = "ScheduledStopPoint_VersionStructure"

    stop_areas: StopAreaRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "stopAreas",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    tariff_zones: TariffZoneRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "tariffZones",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    name_suffix: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "NameSuffix",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    label: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Label",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_stop_code: PrivateCodeStructure | None = field(
        default=None,
        metadata={
            "name": "ShortStopCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    public_code: PublicCodeStructure | None = field(
        default=None,
        metadata={
            "name": "PublicCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    external_stop_point_ref: ExternalObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "ExternalStopPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    url: str | None = field(
        default=None,
        metadata={
            "name": "Url",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    stop_type: StopTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "StopType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    compass_bearing: float | None = field(
        default=None,
        metadata={
            "name": "CompassBearing",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    presentation: PresentationStructure | None = field(
        default=None,
        metadata={
            "name": "Presentation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_modes: Sequence[AllPublicTransportModesEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "VehicleModes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    for_alighting: bool | None = field(
        default=None,
        metadata={
            "name": "ForAlighting",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    for_boarding: bool | None = field(
        default=None,
        metadata={
            "name": "ForBoarding",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    request_stop: bool | None = field(
        default=None,
        metadata={
            "name": "RequestStop",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    request_method_type: RequestMethodTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "RequestMethodType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "noneRequired",
        },
    )
    boarding_request_method: Sequence[RequestMethodTypeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "BoardingRequestMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "noneRequired",
            "tokens": True,
        },
    )
    alighting_request_method: Sequence[RequestMethodTypeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "AlightingRequestMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "noneRequired",
            "tokens": True,
        },
    )
    country_ref: CountryRef | None = field(
        default=None,
        metadata={
            "name": "CountryRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    topographic_place_ref_or_topographic_place_view: (
        TopographicPlaceRef | TopographicPlaceView | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TopographicPlaceRef",
                    "type": TopographicPlaceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TopographicPlaceView",
                    "type": TopographicPlaceView,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    at_centre: bool | None = field(
        default=None,
        metadata={
            "name": "AtCentre",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
