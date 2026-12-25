from decimal import Decimal
from netex.models.access_feature_enumeration import AccessFeatureEnumeration
from netex.models.access_space import AccessSpace
from netex.models.access_space_type_enumeration import AccessSpaceTypeEnumeration
from netex.models.access_spaces_rel_structure import AccessSpacesRelStructure
from netex.models.accessibility_assessment import AccessibilityAssessment
from netex.models.accessibility_info_facility_enumeration import AccessibilityInfoFacilityEnumeration
from netex.models.accessibility_info_facility_list import AccessibilityInfoFacilityList
from netex.models.accessibility_limitation import AccessibilityLimitation
from netex.models.accessibility_limitations_rel_structure import AccessibilityLimitationsRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.audible_signals_available import AudibleSignalsAvailable
from netex.models.authority import Authority
from netex.models.authority_ref import AuthorityRef
from netex.models.boarding_position import BoardingPosition
from netex.models.boarding_position_type_enumeration import BoardingPositionTypeEnumeration
from netex.models.boarding_positions_rel_structure import BoardingPositionsRelStructure
from netex.models.bus_submode import BusSubmode
from netex.models.bus_submode_enumeration import BusSubmodeEnumeration
from netex.models.codespace import Codespace
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contact_structure import ContactStructure
from netex.models.covered_enumeration import CoveredEnumeration
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_source import DataSource
from netex.models.data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from netex.models.entrance_enumeration import EntranceEnumeration
from netex.models.equipment_place import EquipmentPlace
from netex.models.equipment_places_rel_structure import EquipmentPlacesRelStructure
from netex.models.equipments_rel_structure import EquipmentsRelStructure
from netex.models.gated_enumeration import GatedEnumeration
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.interior import Interior
from netex.models.lighting_enumeration import LightingEnumeration
from netex.models.limitation_status_enumeration import LimitationStatusEnumeration
from netex.models.linear_ring import LinearRing
from netex.models.locale_structure import LocaleStructure
from netex.models.location_structure_2 import LocationStructure2
from netex.models.metro_submode import MetroSubmode
from netex.models.metro_submode_enumeration import MetroSubmodeEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.navigation_path import NavigationPath
from netex.models.navigation_path_ref import NavigationPathRef
from netex.models.navigation_paths_in_frame_rel_structure import NavigationPathsInFrameRelStructure
from netex.models.navigation_paths_rel_structure import NavigationPathsRelStructure
from netex.models.navigation_type_enumeration import NavigationTypeEnumeration
from netex.models.organisation_type_enumeration import OrganisationTypeEnumeration
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.passenger_information_equipment_enumeration import PassengerInformationEquipmentEnumeration
from netex.models.passenger_information_facility_enumeration import PassengerInformationFacilityEnumeration
from netex.models.passenger_information_facility_list import PassengerInformationFacilityList
from netex.models.place_ref_structure import PlaceRefStructure
from netex.models.polygon import Polygon
from netex.models.pos import Pos
from netex.models.public_use_enumeration import PublicUseEnumeration
from netex.models.publication_delivery import PublicationDelivery
from netex.models.quay import Quay
from netex.models.quay_type_enumeration import QuayTypeEnumeration
from netex.models.quays_rel_structure import QuaysRelStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.simple_point_version_structure import SimplePointVersionStructure
from netex.models.site_entrances_rel_structure import SiteEntrancesRelStructure
from netex.models.site_facility_set import SiteFacilitySet
from netex.models.site_facility_set_ref import SiteFacilitySetRef
from netex.models.site_facility_sets_in_frame_rel_structure import SiteFacilitySetsInFrameRelStructure
from netex.models.site_facility_sets_rel_structure import SiteFacilitySetsRelStructure
from netex.models.site_frame import SiteFrame
from netex.models.site_path_link_end_structure import SitePathLinkEndStructure
from netex.models.site_ref_structure import SiteRefStructure
from netex.models.step_free_access import StepFreeAccess
from netex.models.stop_place import StopPlace
from netex.models.stop_place_entrance import StopPlaceEntrance
from netex.models.stop_place_entrance_ref import StopPlaceEntranceRef
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.tariff_zone_ref import TariffZoneRef
from netex.models.tariff_zone_refs_rel_structure import TariffZoneRefsRelStructure
from netex.models.ticketing_equipment import TicketingEquipment
from netex.models.ticketing_facility_enumeration import TicketingFacilityEnumeration
from netex.models.ticketing_facility_list import TicketingFacilityList
from netex.models.ticketing_service_facility_enumeration import TicketingServiceFacilityEnumeration
from netex.models.ticketing_service_facility_list import TicketingServiceFacilityList
from netex.models.tram_submode import TramSubmode
from netex.models.tram_submode_enumeration import TramSubmodeEnumeration
from netex.models.transfer_duration_structure import TransferDurationStructure
from netex.models.type_of_place_ref import TypeOfPlaceRef
from netex.models.type_of_place_refs_rel_structure import TypeOfPlaceRefsRelStructure
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.wheelchair_access import WheelchairAccess
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2016, 4, 20, 14, 22, 14, 0, 0),
    participant_ref=ParticipantRef(
        value='Rutebanken'
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='NHR:CompositeFrame:nhr',
                data_source_ref_attribute='NHR:DataSource:nhr',
                created=XmlDateTime(2015, 11, 21, 11, 50, 51),
                version='any',
                description=MultilingualString(
                    content=[
                        'Composite frame that unites ResourceFrame and SiteFrame in order to spesify some shared values like version, creation date and codespaces',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='nhr',
                            xmlns='NHR',
                            xmlns_url='http://www.rutebanken.no/nasjonltholdeplassregister'
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_locale=LocaleStructure(
                        default_language='no'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='NHR:ResourceFrame:rf',
                            version='any',
                            data_sources=DataSourcesInFrameRelStructure(
                                data_source=[
                                    DataSource(
                                        id='NHR:DataSource:nhr',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Rutebanken / Nasjonalt holdeplassregister',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Authority(
                                        id='Authority:0',
                                        version='any',
                                        company_number='000000000',
                                        name=MultilingualString(
                                            content=[
                                                'Rutebanken',
                                            ]
                                        ),
                                        legal_name=MultilingualString(
                                            content=[
                                                'RUTEBANKEN AS',
                                            ]
                                        ),
                                        contact_details=ContactStructure(
                                            email='nhr@rutebanken.no',
                                            phone='004712345678',
                                            url='http://www.rutebanen.no/nhr'
                                        ),
                                        organisation_type=[
                                            OrganisationTypeEnumeration.AUTHORITY,
                                        ]
                                    ),
                                ]
                            )
                        ),
                        SiteFrame(
                            id='NHR:SiteFrame:1',
                            version='any',
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='NHR:StopPlace:1',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Jernbanetorget',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Foran Oslo S',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('59.9117492'),
                                                latitude=Decimal('10.749849')
                                            )
                                        ),
                                        accessibility_assessment=AccessibilityAssessment(
                                            id='NHR:AccessibilityAssessment:1',
                                            version='any',
                                            mobility_impaired_access=LimitationStatusEnumeration.TRUE
                                        ),
                                        covered=CoveredEnumeration.OUTDOORS,
                                        gated=GatedEnumeration.OPEN_AREA,
                                        facilities=SiteFacilitySetsRelStructure(
                                            site_facility_set_ref_or_site_facility_set=[
                                                SiteFacilitySetRef(
                                                    value='',
                                                    ref='sfs:1'
                                                ),
                                            ]
                                        ),
                                        parent_site_ref=SiteRefStructure(
                                            value='',
                                            ref='NHR:StopPlace:3'
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        choice_1=BusSubmode(
                                            value=BusSubmodeEnumeration.LOCAL_BUS
                                        ),
                                        stop_place_type=StopTypeEnumeration.ONSTREET_BUS,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='NHR:Quay:1',
                                                    version='any',
                                                    description=MultilingualString(
                                                        content=[
                                                            'Strandgata retning nord',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('59.9117492'),
                                                            latitude=Decimal('10.749849')
                                                        )
                                                    ),
                                                    compass_bearing=120.0,
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                                Quay(
                                                    id='NHR:Quay:2',
                                                    version='any',
                                                    description=MultilingualString(
                                                        content=[
                                                            'Fred Olsens gate retning sør',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('59.9117492'),
                                                            latitude=Decimal('10.749849')
                                                        )
                                                    ),
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='NHR:StopPlace:2',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Jernbanetorget',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Foran Oslo S',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('59.9117492'),
                                                latitude=Decimal('10.749849')
                                            )
                                        ),
                                        accessibility_assessment=AccessibilityAssessment(
                                            id='NHR:AccessibilityAssessment:2',
                                            version='any',
                                            mobility_impaired_access=LimitationStatusEnumeration.TRUE
                                        ),
                                        covered=CoveredEnumeration.OUTDOORS,
                                        gated=GatedEnumeration.OPEN_AREA,
                                        facilities=SiteFacilitySetsRelStructure(
                                            site_facility_set_ref_or_site_facility_set=[
                                                SiteFacilitySetRef(
                                                    value='',
                                                    ref='sfs:1'
                                                ),
                                            ]
                                        ),
                                        parent_site_ref=SiteRefStructure(
                                            value='',
                                            ref='NHR:StopPlace:3'
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.TRAM,
                                        choice_1=TramSubmode(
                                            value=TramSubmodeEnumeration.CITY_TRAM
                                        ),
                                        stop_place_type=StopTypeEnumeration.ONSTREET_TRAM,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='NHR:Quay:3',
                                                    version='any',
                                                    description=MultilingualString(
                                                        content=[
                                                            'Strandgata retning nord',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('59.9117492'),
                                                            latitude=Decimal('10.749849')
                                                        )
                                                    ),
                                                    compass_bearing=120.0,
                                                    quay_type=QuayTypeEnumeration.TRAM_PLATFORM
                                                ),
                                                Quay(
                                                    id='NHR:Quay:4',
                                                    version='any',
                                                    description=MultilingualString(
                                                        content=[
                                                            'Fred Olsens gate retning sør',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('59.9117492'),
                                                            latitude=Decimal('10.749849')
                                                        )
                                                    ),
                                                    quay_type=QuayTypeEnumeration.TRAM_PLATFORM
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='NHR:StopPlace:3',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Jernbanetorget',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Foran Oslo S',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('59.9117492'),
                                                latitude=Decimal('10.749849')
                                            )
                                        ),
                                        place_types=TypeOfPlaceRefsRelStructure(
                                            type_of_place_ref=[
                                                TypeOfPlaceRef(
                                                    value='',
                                                    ref='multimodalStopPlace'
                                                ),
                                            ]
                                        ),
                                        covered=CoveredEnumeration.OUTDOORS,
                                        gated=GatedEnumeration.OPEN_AREA,
                                        choice=AuthorityRef(
                                            value='',
                                            ref='org:auth:ruter'
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        other_transport_modes=[
                                            AllPublicTransportModesEnumeration.TRAM,
                                        ],
                                        tariff_zones=TariffZoneRefsRelStructure(
                                            tariff_zone_ref_dummy=[
                                                TariffZoneRef(
                                                    value='',
                                                    ref='tz:osl:1'
                                                ),
                                            ]
                                        ),
                                        stop_place_type=StopTypeEnumeration.OTHER
                                    ),
                                    StopPlace(
                                        id='sp:osl:4',
                                        version='any',
                                        name=MultilingualString(
                                            lang='no-NO',
                                            content=[
                                                'Jernbanetorget',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Biskop Gunnerus gate mellom Oslo S og Oslo City',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('59.9117492'),
                                                latitude=Decimal('10.749849')
                                            )
                                        ),
                                        place_types=TypeOfPlaceRefsRelStructure(
                                            type_of_place_ref=[
                                                TypeOfPlaceRef(
                                                    value='',
                                                    ref='monomodalStopPlace'
                                                ),
                                            ]
                                        ),
                                        accessibility_assessment=AccessibilityAssessment(
                                            id='NHR:AccessibilityAssessment:3',
                                            version='any',
                                            mobility_impaired_access=LimitationStatusEnumeration.TRUE,
                                            limitations=AccessibilityLimitationsRelStructure(
                                                accessibility_limitation=AccessibilityLimitation(
                                                    id='NHR:AccessibilityAssessment:3',
                                                    version='any',
                                                    wheelchair_access=WheelchairAccess(
                                                        value=LimitationStatusEnumeration.TRUE
                                                    ),
                                                    step_free_access=StepFreeAccess(
                                                        value=LimitationStatusEnumeration.TRUE
                                                    ),
                                                    audible_signals_available=AudibleSignalsAvailable(
                                                        value=LimitationStatusEnumeration.TRUE
                                                    )
                                                )
                                            )
                                        ),
                                        covered=CoveredEnumeration.OUTDOORS,
                                        gated=GatedEnumeration.OPEN_AREA,
                                        facilities=SiteFacilitySetsRelStructure(
                                            site_facility_set_ref_or_site_facility_set=[
                                                SiteFacilitySetRef(
                                                    value='',
                                                    ref='sfs:1'
                                                ),
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        choice_1=BusSubmode(
                                            value=BusSubmodeEnumeration.LOCAL_BUS
                                        ),
                                        stop_place_type=StopTypeEnumeration.ONSTREET_BUS,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='NHR:Quay:5',
                                                    version='any',
                                                    description=MultilingualString(
                                                        content=[
                                                            'Biskop Gunnerus gate v/Oslo S retning øst',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('59.9117492'),
                                                            latitude=Decimal('10.749849')
                                                        )
                                                    ),
                                                    compass_bearing=120.0,
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                                Quay(
                                                    id='NHR:Quay:6',
                                                    version='any',
                                                    description=MultilingualString(
                                                        content=[
                                                            'Biskop Gunnerus v/Oslo City gate retning vest',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('59.9117492'),
                                                            latitude=Decimal('10.749849')
                                                        )
                                                    ),
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='NHR:StopPlace:6',
                                        version='any',
                                        name=MultilingualString(
                                            lang='no-NO',
                                            content=[
                                                'Jernbanetorget',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Biskop Gunnerus gate ved Europarådets plass',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('59.9117492'),
                                                latitude=Decimal('10.749849')
                                            )
                                        ),
                                        place_types=TypeOfPlaceRefsRelStructure(
                                            type_of_place_ref=[
                                                TypeOfPlaceRef(
                                                    value='',
                                                    ref='monomodalStopPlace'
                                                ),
                                            ]
                                        ),
                                        accessibility_assessment=AccessibilityAssessment(
                                            id='NHR:AccessibilityAssessment:4',
                                            version='any',
                                            mobility_impaired_access=LimitationStatusEnumeration.TRUE,
                                            limitations=AccessibilityLimitationsRelStructure(
                                                accessibility_limitation=AccessibilityLimitation(
                                                    id='NHR:AccessibilityAssessment:4',
                                                    version='any',
                                                    wheelchair_access=WheelchairAccess(
                                                        value=LimitationStatusEnumeration.TRUE
                                                    ),
                                                    step_free_access=StepFreeAccess(
                                                        value=LimitationStatusEnumeration.TRUE
                                                    )
                                                )
                                            )
                                        ),
                                        covered=CoveredEnumeration.OUTDOORS,
                                        gated=GatedEnumeration.OPEN_AREA,
                                        facilities=SiteFacilitySetsRelStructure(
                                            site_facility_set_ref_or_site_facility_set=[
                                                SiteFacilitySetRef(
                                                    value='',
                                                    ref='sfs:1'
                                                ),
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.TRAM,
                                        choice_1=TramSubmode(
                                            value=TramSubmodeEnumeration.LOCAL_TRAM
                                        ),
                                        stop_place_type=StopTypeEnumeration.ONSTREET_TRAM,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='NHR:Quay:7',
                                                    version='any',
                                                    description=MultilingualString(
                                                        content=[
                                                            'Biskop Gunnerus gate ved Europarådets plass retning øst',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('59.9117492'),
                                                            latitude=Decimal('10.749849')
                                                        )
                                                    ),
                                                    compass_bearing=120.0,
                                                    quay_type=QuayTypeEnumeration.TRAM_PLATFORM
                                                ),
                                                Quay(
                                                    id='NHR:Quay:8',
                                                    version='any',
                                                    description=MultilingualString(
                                                        content=[
                                                            'Biskop Gunnerus gate ved Europarådets plass retning vest',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('59.9117492'),
                                                            latitude=Decimal('10.749849')
                                                        )
                                                    ),
                                                    quay_type=QuayTypeEnumeration.TRAM_PLATFORM
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='NHR:StopPlace:7',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Jernbanetorget',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'T-Bane Oslo S',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('59.9117492'),
                                                latitude=Decimal('10.749849')
                                            )
                                        ),
                                        place_types=TypeOfPlaceRefsRelStructure(
                                            type_of_place_ref=[
                                                TypeOfPlaceRef(
                                                    value='',
                                                    ref='monomodalStopPlace'
                                                ),
                                            ]
                                        ),
                                        accessibility_assessment=AccessibilityAssessment(
                                            id='NHR:AccessibilityAssessment:5',
                                            version='any',
                                            mobility_impaired_access=LimitationStatusEnumeration.TRUE,
                                            limitations=AccessibilityLimitationsRelStructure(
                                                accessibility_limitation=AccessibilityLimitation(
                                                    id='NHR:AccessibilityAssessment:5',
                                                    version='any',
                                                    wheelchair_access=WheelchairAccess(
                                                        value=LimitationStatusEnumeration.TRUE
                                                    ),
                                                    step_free_access=StepFreeAccess(
                                                        value=LimitationStatusEnumeration.TRUE
                                                    )
                                                )
                                            )
                                        ),
                                        covered=CoveredEnumeration.INDOORS,
                                        gated=GatedEnumeration.OPEN_AREA,
                                        facilities=SiteFacilitySetsRelStructure(
                                            site_facility_set_ref_or_site_facility_set=[
                                                SiteFacilitySetRef(
                                                    value='',
                                                    ref='sfs:1'
                                                ),
                                            ]
                                        ),
                                        parent_site_ref=SiteRefStructure(
                                            value='',
                                            ref='sp:osl:3'
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.METRO,
                                        choice_1=MetroSubmode(
                                            value=MetroSubmodeEnumeration.METRO
                                        ),
                                        stop_place_type=StopTypeEnumeration.METRO_STATION,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='NHR:Quay:9',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            '1',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'Retning vest',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('59.9117492'),
                                                            latitude=Decimal('10.749849')
                                                        )
                                                    ),
                                                    quay_type=QuayTypeEnumeration.METRO_PLATFORM
                                                ),
                                                Quay(
                                                    id='NHR:Quay:10',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            '2',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'Retning øst',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('59.9117492'),
                                                            latitude=Decimal('10.749849')
                                                        )
                                                    ),
                                                    quay_type=QuayTypeEnumeration.METRO_PLATFORM
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='NHR:StopPlace:8',
                                        version='any',
                                        name=MultilingualString(
                                            lang='no-NO',
                                            content=[
                                                'Oslo S',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('59.9117492'),
                                                latitude=Decimal('10.749849')
                                            )
                                        ),
                                        place_types=TypeOfPlaceRefsRelStructure(
                                            type_of_place_ref=[
                                                TypeOfPlaceRef(
                                                    value='',
                                                    ref='monomodalStopPlace'
                                                ),
                                            ]
                                        ),
                                        accessibility_assessment=AccessibilityAssessment(
                                            id='NHR:AccessibilityAssessment:6',
                                            version='any',
                                            mobility_impaired_access=LimitationStatusEnumeration.TRUE,
                                            limitations=AccessibilityLimitationsRelStructure(
                                                accessibility_limitation=AccessibilityLimitation(
                                                    id='NHR:AccessibilityAssessment:6',
                                                    version='any',
                                                    wheelchair_access=WheelchairAccess(
                                                        value=LimitationStatusEnumeration.TRUE
                                                    ),
                                                    step_free_access=StepFreeAccess(
                                                        value=LimitationStatusEnumeration.TRUE
                                                    ),
                                                    audible_signals_available=AudibleSignalsAvailable(
                                                        value=LimitationStatusEnumeration.TRUE
                                                    )
                                                )
                                            )
                                        ),
                                        covered=CoveredEnumeration.INDOORS,
                                        gated=GatedEnumeration.OPEN_AREA,
                                        facilities=SiteFacilitySetsRelStructure(
                                            site_facility_set_ref_or_site_facility_set=[
                                                SiteFacilitySetRef(
                                                    value='',
                                                    ref='sfs:1'
                                                ),
                                            ]
                                        ),
                                        entrances=SiteEntrancesRelStructure(
                                            parking_entrance_ref_or_entrance_ref_or_entrance=[
                                                StopPlaceEntrance(
                                                    id='NHR:Entrance:1',
                                                    version='any',
                                                    entrance_type=EntranceEnumeration.AUTOMATIC_DOOR,
                                                    width=Decimal('1.5'),
                                                    height=Decimal('2.2')
                                                ),
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.RAIL,
                                        stop_place_type=StopTypeEnumeration.RAIL_STATION,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='NHR:Quay:100',
                                                    version='any',
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('59.9117492'),
                                                            latitude=Decimal('10.749849')
                                                        )
                                                    ),
                                                    covered=CoveredEnumeration.COVERED,
                                                    quay_type=QuayTypeEnumeration.RAIL_PLATFORM,
                                                    boarding_positions=BoardingPositionsRelStructure(
                                                        boarding_position_ref_or_boarding_position=[
                                                            BoardingPosition(
                                                                id='NHR:BoardingPosition:1',
                                                                version='any',
                                                                label=MultilingualString(
                                                                    content=[
                                                                        'A',
                                                                    ]
                                                                ),
                                                                boarding_position_type=BoardingPositionTypeEnumeration.POSITION_ON_RAIL_PLATFORM
                                                            ),
                                                            BoardingPosition(
                                                                id='NHR:BoardingPosition:2',
                                                                version='any',
                                                                label=MultilingualString(
                                                                    content=[
                                                                        'B',
                                                                    ]
                                                                ),
                                                                boarding_position_type=BoardingPositionTypeEnumeration.POSITION_ON_RAIL_PLATFORM
                                                            ),
                                                            BoardingPosition(
                                                                id='NHR:BoardingPosition:3',
                                                                version='any',
                                                                label=MultilingualString(
                                                                    content=[
                                                                        'C',
                                                                    ]
                                                                ),
                                                                boarding_position_type=BoardingPositionTypeEnumeration.POSITION_ON_RAIL_PLATFORM
                                                            ),
                                                            BoardingPosition(
                                                                id='NHR:BoardingPosition:4',
                                                                version='any',
                                                                label=MultilingualString(
                                                                    content=[
                                                                        'D',
                                                                    ]
                                                                ),
                                                                boarding_position_type=BoardingPositionTypeEnumeration.POSITION_ON_RAIL_PLATFORM
                                                            ),
                                                            BoardingPosition(
                                                                id='NHR:BoardingPosition:5',
                                                                version='any',
                                                                label=MultilingualString(
                                                                    content=[
                                                                        'E',
                                                                    ]
                                                                ),
                                                                boarding_position_type=BoardingPositionTypeEnumeration.POSITION_ON_RAIL_PLATFORM
                                                            ),
                                                            BoardingPosition(
                                                                id='NHR:BoardingPosition:6',
                                                                version='any',
                                                                label=MultilingualString(
                                                                    content=[
                                                                        'F',
                                                                    ]
                                                                ),
                                                                boarding_position_type=BoardingPositionTypeEnumeration.POSITION_ON_RAIL_PLATFORM
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        access_spaces=AccessSpacesRelStructure(
                                            access_space_ref_or_access_space=[
                                                AccessSpace(
                                                    id='NHR:AccessSpace:1',
                                                    version='any',
                                                    polygon_or_multi_surface=Polygon(
                                                        id='OsloS',
                                                        interior=[
                                                            Interior(
                                                                linear_ring=LinearRing(
                                                                    pos_or_point_property_or_pos_list=[
                                                                        Pos(
                                                                            value=[
                                                                                10.12,
                                                                                59.383,
                                                                            ]
                                                                        ),
                                                                        Pos(
                                                                            value=[
                                                                                10.11,
                                                                                59.373,
                                                                            ]
                                                                        ),
                                                                        Pos(
                                                                            value=[
                                                                                10.1,
                                                                                59.363,
                                                                            ]
                                                                        ),
                                                                        Pos(
                                                                            value=[
                                                                                10.12,
                                                                                59.343,
                                                                            ]
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    public_use=PublicUseEnumeration.ALL,
                                                    covered=CoveredEnumeration.INDOORS,
                                                    lighting=LightingEnumeration.WELL_LIT,
                                                    all_areas_wheelchair_accessible=True,
                                                    equipment_places=EquipmentPlacesRelStructure(
                                                        equipment_place_ref_or_equipment_place=[
                                                            EquipmentPlace(
                                                                id='NHR:EquipmentPlace:1',
                                                                version='any',
                                                                centroid=SimplePointVersionStructure(
                                                                    location=LocationStructure2(
                                                                        longitude=Decimal('59.9117492'),
                                                                        latitude=Decimal('10.749849')
                                                                    )
                                                                ),
                                                                place_equipments=EquipmentsRelStructure(
                                                                    choice=[
                                                                        TicketingEquipment(
                                                                            id='NHR:TicketingEquipment:1',
                                                                            version='any',
                                                                            vehicle_modes=[
                                                                                AllPublicTransportModesEnumeration.RAIL,
                                                                                AllPublicTransportModesEnumeration.BUS,
                                                                            ],
                                                                            number_of_machines=4,
                                                                            ticketing_facility_list=TicketingFacilityList(
                                                                                value=[
                                                                                    TicketingFacilityEnumeration.TICKET_OFFICE,
                                                                                    TicketingFacilityEnumeration.MOBILE_TICKETING,
                                                                                    TicketingFacilityEnumeration.TICKET_MACHINES,
                                                                                ]
                                                                            ),
                                                                            ticketing_service_facility_list=TicketingServiceFacilityList(
                                                                                value=[
                                                                                    TicketingServiceFacilityEnumeration.RESERVATIONS,
                                                                                    TicketingServiceFacilityEnumeration.PURCHASE,
                                                                                ]
                                                                            )
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    entrances=SiteEntrancesRelStructure(
                                                        parking_entrance_ref_or_entrance_ref_or_entrance=[
                                                            StopPlaceEntranceRef(
                                                                value='',
                                                                ref='NHR:Entrance:1'
                                                            ),
                                                        ]
                                                    ),
                                                    access_space_type=AccessSpaceTypeEnumeration.CONCOURSE
                                                ),
                                            ]
                                        ),
                                        navigation_paths=NavigationPathsRelStructure(
                                            navigation_path_ref_or_navigation_path=[
                                                NavigationPathRef(
                                                    value='',
                                                    ref='np:1'
                                                ),
                                                NavigationPathRef(
                                                    value='',
                                                    ref='np:2'
                                                ),
                                                NavigationPathRef(
                                                    value='',
                                                    ref=''
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            navigation_paths=NavigationPathsInFrameRelStructure(
                                site_navigation_path_or_navigation_path=[
                                    NavigationPath(
                                        id='np:1',
                                        version='any',
                                        distance=Decimal('12.3'),
                                        from_value=SitePathLinkEndStructure(
                                            choice=PlaceRefStructure(
                                                value='',
                                                ref='sp:osl:7:entr:1'
                                            )
                                        ),
                                        to=SitePathLinkEndStructure(
                                            choice=PlaceRefStructure(
                                                value='',
                                                ref='q:sp:osl:7:spor1'
                                            )
                                        ),
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT15M0S"),
                                            frequent_traveller_duration=XmlDuration("PT4M0S"),
                                            occasional_traveller_duration=XmlDuration("PT6M0S"),
                                            mobility_restricted_traveller_duration=XmlDuration("PT10M0S")
                                        ),
                                        access_feature_list=[
                                            AccessFeatureEnumeration.ESCALATOR,
                                            AccessFeatureEnumeration.CONCOURSE,
                                            AccessFeatureEnumeration.TRAVELATOR,
                                        ],
                                        navigation_type=NavigationTypeEnumeration.STREET_TO_QUAY
                                    ),
                                    NavigationPath(
                                        id='np:2',
                                        version='any',
                                        distance=Decimal('15.3'),
                                        from_value=SitePathLinkEndStructure(
                                            choice=PlaceRefStructure(
                                                value='',
                                                ref='sp:osl:7:entr:1'
                                            )
                                        ),
                                        to=SitePathLinkEndStructure(
                                            choice=PlaceRefStructure(
                                                value='',
                                                ref='par:osl:1'
                                            )
                                        ),
                                        transfer_duration=TransferDurationStructure(
                                            default_duration=XmlDuration("PT15M0S"),
                                            frequent_traveller_duration=XmlDuration("PT4M0S"),
                                            occasional_traveller_duration=XmlDuration("PT6M0S"),
                                            mobility_restricted_traveller_duration=XmlDuration("PT10M0S")
                                        ),
                                        access_feature_list=[
                                            AccessFeatureEnumeration.STREET,
                                        ],
                                        navigation_type=NavigationTypeEnumeration.STREET_TO_HALL
                                    ),
                                ]
                            ),
                            site_facility_sets=SiteFacilitySetsInFrameRelStructure(
                                site_facility_set=[
                                    SiteFacilitySet(
                                        id='sfs:1',
                                        version='any',
                                        accessibility_info_facility_list=AccessibilityInfoFacilityList(
                                            value=[
                                                AccessibilityInfoFacilityEnumeration.LARGE_PRINT_TIMETABLES,
                                                AccessibilityInfoFacilityEnumeration.AUDIO_FOR_HEARING_IMPAIRED,
                                                AccessibilityInfoFacilityEnumeration.AUDIO_INFORMATION,
                                                AccessibilityInfoFacilityEnumeration.DISPLAYS_FOR_VISUALLY_IMPAIRED,
                                            ]
                                        ),
                                        passenger_information_equipment_list=[
                                            PassengerInformationEquipmentEnumeration.TIMETABLE_POSTER,
                                        ],
                                        passenger_information_facility_list=PassengerInformationFacilityList(
                                            value=[
                                                PassengerInformationFacilityEnumeration.PASSENGER_INFORMATION_DISPLAY,
                                                PassengerInformationFacilityEnumeration.REAL_TIME_CONNECTIONS,
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                    ]
                )
            ),
        ]
    )
)
