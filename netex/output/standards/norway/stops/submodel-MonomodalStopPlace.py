from decimal import Decimal
from netex.models.accessibility_assessment import AccessibilityAssessment
from netex.models.accessibility_info_facility_enumeration import AccessibilityInfoFacilityEnumeration
from netex.models.accessibility_info_facility_list import AccessibilityInfoFacilityList
from netex.models.accessibility_limitation import AccessibilityLimitation
from netex.models.accessibility_limitations_rel_structure import AccessibilityLimitationsRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.alternative_name import AlternativeName
from netex.models.alternative_names_rel_structure import AlternativeNamesRelStructure
from netex.models.audible_signals_available import AudibleSignalsAvailable
from netex.models.bus_submode import BusSubmode
from netex.models.bus_submode_enumeration import BusSubmodeEnumeration
from netex.models.compass_bearing8_enumeration import CompassBearing8Enumeration
from netex.models.covered_enumeration import CoveredEnumeration
from netex.models.gated_enumeration import GatedEnumeration
from netex.models.lighting_enumeration import LightingEnumeration
from netex.models.limitation_status_enumeration import LimitationStatusEnumeration
from netex.models.location_structure_2 import LocationStructure2
from netex.models.multilingual_string import MultilingualString
from netex.models.name_type_enumeration import NameTypeEnumeration
from netex.models.passenger_information_equipment_enumeration import PassengerInformationEquipmentEnumeration
from netex.models.passenger_information_facility_enumeration import PassengerInformationFacilityEnumeration
from netex.models.passenger_information_facility_list import PassengerInformationFacilityList
from netex.models.pos import Pos
from netex.models.private_code import PrivateCode
from netex.models.private_codes import PrivateCodes
from netex.models.quay import Quay
from netex.models.quay_ref import QuayRef
from netex.models.quay_type_enumeration import QuayTypeEnumeration
from netex.models.quays_rel_structure import QuaysRelStructure
from netex.models.road_address import RoadAddress
from netex.models.simple_point_version_structure import SimplePointVersionStructure
from netex.models.site_facility_set import SiteFacilitySet
from netex.models.site_facility_sets_rel_structure import SiteFacilitySetsRelStructure
from netex.models.step_free_access import StepFreeAccess
from netex.models.stop_place import StopPlace
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.tariff_zone_ref import TariffZoneRef
from netex.models.tariff_zone_refs_rel_structure import TariffZoneRefsRelStructure
from netex.models.wheelchair_access import WheelchairAccess
from xsdata.models.datatype import XmlDateTime


obj = StopPlace(
    id='id0',
    created=XmlDateTime(2006, 5, 4, 18, 13, 51),
    version='any',
    private_codes=PrivateCodes(
        private_code=[
            PrivateCode(
                value='PrivateCode'
            ),
        ]
    ),
    name=MultilingualString(
        lang='en-US',
        content=[
            'Name',
        ]
    ),
    description=MultilingualString(
        lang='en-US',
        content=[
            'Description',
        ]
    ),
    centroid=SimplePointVersionStructure(
        location=LocationStructure2(
            longitude=Decimal(0),
            latitude=Decimal(0),
            altitude=Decimal(2000),
            pos=Pos(
                value=[
                    0.0,
                ]
            ),
            precision=Decimal(0)
        )
    ),
    accessibility_assessment=AccessibilityAssessment(
        id='1',
        mobility_impaired_access=LimitationStatusEnumeration.TRUE,
        limitations=AccessibilityLimitationsRelStructure(
            accessibility_limitation=AccessibilityLimitation(
                id='1',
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
    alternative_names=AlternativeNamesRelStructure(
        alternative_name=[
            AlternativeName(
                lang='no-NO',
                name_type=NameTypeEnumeration.ALIAS,
                type_of_name='TypeOfName',
                name=MultilingualString(
                    lang='no-NO',
                    content=[
                        'Name',
                    ]
                )
            ),
        ]
    ),
    facilities=SiteFacilitySetsRelStructure(
        site_facility_set_ref_or_site_facility_set=[
            SiteFacilitySet(
                id='id252',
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
    ),
    transport_mode=AllPublicTransportModesEnumeration.BUS,
    choice_1=BusSubmode(
        value=BusSubmodeEnumeration.LOCAL_BUS
    ),
    tariff_zones=TariffZoneRefsRelStructure(
        tariff_zone_ref_dummy=[
            TariffZoneRef(
                value='',
                version='any',
                ref='ref180'
            ),
        ]
    ),
    stop_place_type=StopTypeEnumeration.ONSTREET_BUS,
    border_crossing=False,
    quays=QuaysRelStructure(
        taxi_stand_ref_or_quay_ref_or_quay=[
            QuayRef(
                value='',
                version='any',
                ref='ref195'
            ),
            Quay(
                id='id201',
                version='any',
                name=MultilingualString(
                    lang='en-US',
                    content=[
                        'Name',
                    ]
                ),
                description=MultilingualString(
                    lang='en-US',
                    content=[
                        'Description',
                    ]
                ),
                centroid=SimplePointVersionStructure(
                    location=LocationStructure2(
                        longitude=Decimal(0),
                        latitude=Decimal(0),
                        altitude=Decimal(2000),
                        pos=Pos(
                            value=[
                                0.0,
                            ]
                        ),
                        precision=Decimal(0)
                    )
                ),
                road_address=RoadAddress(
                    id='1',
                    road_number='RoadNumber',
                    road_name=MultilingualString(
                        lang='en-US',
                        content=[
                            'RoadName',
                        ]
                    )
                ),
                covered=CoveredEnumeration.INDOORS,
                gated=GatedEnumeration.GATED_AREA,
                lighting=LightingEnumeration.WELL_LIT,
                alighting_use=True,
                label=MultilingualString(
                    lang='en-US',
                    content=[
                        'Label1',
                    ]
                ),
                compass_octant=CompassBearing8Enumeration.SW,
                quay_type=QuayTypeEnumeration.BUS_STOP
            ),
        ]
    )
)
