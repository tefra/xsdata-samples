from decimal import Decimal
from netex.models.accessibility_assessment import AccessibilityAssessment
from netex.models.accessibility_limitation import AccessibilityLimitation
from netex.models.accessibility_limitations_rel_structure import AccessibilityLimitationsRelStructure
from netex.models.administrative_zone_ref_structure import AdministrativeZoneRefStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.alternative_name import AlternativeName
from netex.models.alternative_names_rel_structure import AlternativeNamesRelStructure
from netex.models.class_ref_structure import ClassRefStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref import CodespaceRef
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_role_type_enumeration import DataRoleTypeEnumeration
from netex.models.data_source import DataSource
from netex.models.data_source_ref_structure import DataSourceRefStructure
from netex.models.data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from netex.models.empty_type_2 import EmptyType2
from netex.models.entity_in_version_structure import AlternativeText
from netex.models.entity_in_version_structure import AlternativeTextsRelStructure
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.general_organisation import GeneralOrganisation
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.key_list import KeyList
from netex.models.key_value_structure import KeyValueStructure
from netex.models.limitation_status_enumeration import LimitationStatusEnumeration
from netex.models.location_structure_2 import LocationStructure2
from netex.models.modification_set_enumeration import ModificationSetEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.network_filter_by_value_structure import NetworkFilterByValueStructure
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.network_ref import NetworkRef
from netex.models.object_by_value_group_object_references import ObjectByValueGroupObjectReferences
from netex.models.organisation_ref_structure import OrganisationRefStructure
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.pos import Pos
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.quay import Quay
from netex.models.quay_type_enumeration import QuayTypeEnumeration
from netex.models.quays_rel_structure import QuaysRelStructure
from netex.models.request_method_type_enumeration import RequestMethodTypeEnumeration
from netex.models.resource_frame import ResourceFrame
from netex.models.responsibility_role_assignment import ResponsibilityRoleAssignment
from netex.models.responsibility_role_assignments_rel_structure import ResponsibilityRoleAssignmentsRelStructure
from netex.models.responsibility_set import ResponsibilitySet
from netex.models.responsibility_set_ref_structure import ResponsibilitySetRefStructure
from netex.models.responsibility_sets_in_frame_rel_structure import ResponsibilitySetsInFrameRelStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.simple_point_version_structure import SimplePointVersionStructure
from netex.models.site_entrances_rel_structure import SiteEntrancesRelStructure
from netex.models.site_frame import SiteFrame
from netex.models.stakeholder_role_type_enumeration import StakeholderRoleTypeEnumeration
from netex.models.stop_area import StopArea
from netex.models.stop_area_ref_structure import StopAreaRefStructure
from netex.models.stop_area_refs_rel_structure import StopAreaRefsRelStructure
from netex.models.stop_areas_in_frame_rel_structure import StopAreasInFrameRelStructure
from netex.models.stop_place import StopPlace
from netex.models.stop_place_entrance import StopPlaceEntrance
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.timing_point_status_enumeration import TimingPointStatusEnumeration
from netex.models.topographic_place_ref import TopographicPlaceRef
from netex.models.transport_administrative_zone_ref import TransportAdministrativeZoneRef
from netex.models.transport_administrative_zone_ref_structure import TransportAdministrativeZoneRefStructure
from netex.models.type_of_codespace_assignment import TypeOfCodespaceAssignment
from netex.models.type_of_frame_ref import TypeOfFrameRef
from netex.models.type_of_place import TypeOfPlace
from netex.models.type_of_place_ref import TypeOfPlaceRef
from netex.models.type_of_place_refs_rel_structure import TypeOfPlaceRefsRelStructure
from netex.models.type_of_zone import TypeOfZone
from netex.models.type_of_zone_ref import TypeOfZoneRef
from netex.models.type_of_zone_refs_rel_structure import TypeOfZoneRefsRelStructure
from netex.models.types_of_frame_rel_structure import TypeOfFrame
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.value_set import ValueSet
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.wheelchair_access import WheelchairAccess
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2001, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2017, 1, 1, 0, 0, 0, 0, 0),
        description=MultilingualString(
            content=[
                'Request for  NaPTan  data  are ',
            ]
        ),
        topics=PublicationRequestStructure.Topics(
            network_frame_topic=[
                NetworkFrameTopicStructure(
                    choice=EmptyType2.VALUE,
                    type_of_frame_ref=TypeOfFrameRef(
                        value='',
                        ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP_OFFER:EIRE_NP',
                        version_ref='any'
                    ),
                    choice_1=[
                        NetworkFilterByValueStructure(
                            object_references=ObjectByValueGroupObjectReferences(
                                choice=[
                                    TransportAdministrativeZoneRef(
                                        value='',
                                        ref='nptgAdminArea:700'
                                    ),
                                    TransportAdministrativeZoneRef(
                                        value='',
                                        ref='nptgAdminArea:086'
                                    ),
                                    TransportAdministrativeZoneRef(
                                        value='',
                                        ref='nptgAdminArea:110'
                                    ),
                                ]
                            ),
                            network_ref=NetworkRef(
                                value='',
                                ref='NAPTAN',
                                version_ref='napt:v2.4'
                            )
                        ),
                    ]
                ),
            ]
        )
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='epd:IE:NTA:CompositeFrame_IE_PI_STOP_OFFER:NAPTAN-700+086+110:napt',
                data_source_ref_attribute='napt:NTA',
                version='1',
                responsibility_set_ref_attribute='napt:stop_data',
                name=MultilingualString(
                    content=[
                        'Sample extract of NaPTAn data encoded a in NeTEx',
                    ]
                ),
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    version='eix:v1.0',
                    ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP_OFFER:EIRE_NP'
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        CodespaceRef(
                            value='',
                            ref='eix_metadata'
                        ),
                        CodespaceRef(
                            value='',
                            ref='epd_data'
                        ),
                        CodespaceRef(
                            value='',
                            ref='napt_metadata'
                        ),
                        CodespaceRef(
                            value='',
                            ref='nptg_metadata'
                        ),
                        CodespaceRef(
                            value='',
                            ref='naptStop_data'
                        ),
                    ]
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        SiteFrame(
                            id='epd:IE:NTA:SiteFr     ame_IE_PI_STOP:NAPTAN-700:napt',
                            data_source_ref_attribute='napt:NTA',
                            version='9.6',
                            responsibility_set_ref_attribute='nptgAdminArea:700',
                            name=MultilingualString(
                                content=[
                                    'Sample Stop and Stop Area data encoded NeTEx - Area 700',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                version='eix:v1.0',
                                ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP:EIRE_NP'
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_codespace_ref=CodespaceRefStructure(
                                    value='',
                                    ref='naptStop_data'
                                ),
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    version='napt:v2.4',
                                    ref='napt:NTA'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='nptgAdminArea:700',
                                    version_ref='nptg:v2.1'
                                )
                            ),
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='naptStopArea:852G000052',
                                        created=XmlDateTime(2016, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 8, 18, 11, 8, 6),
                                        version='18',
                                        responsibility_set_ref_attribute='nptgAdminArea:852',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Belcoo',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Belcoo',
                                            ]
                                        ),
                                        types=TypeOfZoneRefsRelStructure(
                                            type_of_zone_ref=[
                                                TypeOfZoneRef(
                                                    value='',
                                                    version='napt:v2.1',
                                                    ref='napt:StopAreaType@GPBS'
                                                ),
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('-7.871715806'),
                                                latitude=Decimal('54.29618952'),
                                                pos=Pos(
                                                    value=[
                                                        608351.0,
                                                        838610.0,
                                                    ],
                                                    srs_name='ITM'
                                                )
                                            )
                                        ),
                                        stop_place_type=StopTypeEnumeration.ONSTREET_BUS,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='naptStop:7000B6310001',
                                                    version='11',
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Belcoo',
                                                        ]
                                                    ),
                                                    short_name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Belcoo',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-7.87179252976785'),
                                                            latitude=Decimal('54.296216555426'),
                                                            pos=Pos(
                                                                value=[
                                                                    608346.0,
                                                                    838613.0,
                                                                ],
                                                                srs_name='ITM'
                                                            )
                                                        )
                                                    ),
                                                    place_types=TypeOfPlaceRefsRelStructure(
                                                        type_of_place_ref=[
                                                            TypeOfPlaceRef(
                                                                value='',
                                                                version='napt:v2.1',
                                                                ref='napt:StopType@BCT'
                                                            ),
                                                            TypeOfPlaceRef(
                                                                value='',
                                                                version='napt:v2.1',
                                                                ref='napt:StopType@MKD'
                                                            ),
                                                        ]
                                                    ),
                                                    alternative_names=AlternativeNamesRelStructure(
                                                        alternative_name=[
                                                            AlternativeName(
                                                                id='naptStop:260010966',
                                                                created=XmlDateTime(2019, 12, 20, 12, 48, 19, 283573600, 60),
                                                                changed=XmlDateTime(2019, 12, 20, 12, 48, 19, 283573600, 60),
                                                                version='11',
                                                                name=MultilingualString(
                                                                    lang='ga',
                                                                    content=[
                                                                        'Béal Cú',
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    transport_mode=AllPublicTransportModesEnumeration.BUS,
                                                    public_code=PublicCodeStructure(
                                                        value='631001'
                                                    ),
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='naptStop:700000009127-GBPS',
                                        created=XmlDateTime(2016, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 2, 7, 6, 28, 16),
                                        version='0',
                                        responsibility_set_ref_attribute='nptgAdminArea:700',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Dungannon',
                                            ]
                                        ),
                                        types=TypeOfZoneRefsRelStructure(
                                            type_of_zone_ref=[
                                                TypeOfZoneRef(
                                                    value='',
                                                    version='napt:v2.1',
                                                    ref='napt:StopAreaType@GPBS'
                                                ),
                                            ]
                                        ),
                                        stop_place_type=StopTypeEnumeration.ONSTREET_BUS,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='naptStop:700000009127',
                                                    created=XmlDateTime(2016, 2, 7, 0, 0, 0),
                                                    changed=XmlDateTime(2016, 2, 7, 6, 28, 16),
                                                    version='0',
                                                    responsibility_set_ref_attribute='nptgAdminArea:700',
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Dungannon',
                                                        ]
                                                    ),
                                                    short_name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Dungannon',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-6.77414204945787'),
                                                            latitude=Decimal('-6.77414204945787'),
                                                            pos=Pos(
                                                                value=[
                                                                    679402.0,
                                                                    862088.0,
                                                                ],
                                                                srs_name='ITM'
                                                            )
                                                        )
                                                    ),
                                                    place_types=TypeOfPlaceRefsRelStructure(
                                                        type_of_place_ref=[
                                                            TypeOfPlaceRef(
                                                                value='',
                                                                version='napt:v2.1',
                                                                ref='napt:StopType@BCT'
                                                            ),
                                                            TypeOfPlaceRef(
                                                                value='',
                                                                version='napt:v2.1',
                                                                ref='napt:StopType@MKD'
                                                            ),
                                                        ]
                                                    ),
                                                    alternative_names=AlternativeNamesRelStructure(
                                                        alternative_name=[
                                                            AlternativeName(
                                                                id='naptStop:700000009127',
                                                                created=XmlDateTime(2016, 2, 7, 0, 0, 0),
                                                                changed=XmlDateTime(2016, 2, 7, 6, 28, 16),
                                                                version='11',
                                                                name=MultilingualString(
                                                                    lang='ga',
                                                                    content=[
                                                                        'Dún Geanain',
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    transport_mode=AllPublicTransportModesEnumeration.BUS,
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                                Quay(
                                                    id='naptStop:700000009239',
                                                    created=XmlDateTime(2016, 2, 7, 0, 0, 0),
                                                    changed=XmlDateTime(2017, 3, 14, 16, 36, 41),
                                                    version='14',
                                                    responsibility_set_ref_attribute='nptgAdminArea:700',
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Dungannon',
                                                        ]
                                                    ),
                                                    short_name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Dungannon',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-6.77414204945787'),
                                                            latitude=Decimal('54.5010015533382'),
                                                            pos=Pos(
                                                                value=[
                                                                    679402.0,
                                                                    862088.0,
                                                                ],
                                                                srs_name='ITM'
                                                            )
                                                        )
                                                    ),
                                                    place_types=TypeOfPlaceRefsRelStructure(
                                                        type_of_place_ref=[
                                                            TypeOfPlaceRef(
                                                                value='',
                                                                version='napt:v2.1',
                                                                ref='napt:StopType@BCT'
                                                            ),
                                                            TypeOfPlaceRef(
                                                                value='',
                                                                version='napt:v2.1',
                                                                ref='napt:StopType@CUS'
                                                            ),
                                                        ]
                                                    ),
                                                    alternative_names=AlternativeNamesRelStructure(
                                                        alternative_name=[
                                                            AlternativeName(
                                                                id='naptStop:700000009239',
                                                                created=XmlDateTime(2016, 2, 7, 0, 0, 0),
                                                                changed=XmlDateTime(2016, 2, 7, 6, 28, 16),
                                                                version='11',
                                                                name=MultilingualString(
                                                                    lang='ga',
                                                                    content=[
                                                                        'Dún Geanain',
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    transport_mode=AllPublicTransportModesEnumeration.BUS,
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='epd:IE:NTA:ServiceFrame_IE_PI_STOP:NAPTAN-700:napt',
                            data_source_ref_attribute='napt:NTA',
                            version='9.6',
                            responsibility_set_ref_attribute='nptgAdminArea:700',
                            name=MultilingualString(
                                content=[
                                    'Sample Stop and Stop Area data encoded NeTEx - Area 700',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                version='eix:v1.0',
                                ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP:EIRE_NP'
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_codespace_ref=CodespaceRefStructure(
                                    value='',
                                    ref='naptStop_data'
                                ),
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    version='napt:v2.4',
                                    ref='napt:NTA'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='nptgAdminArea:700',
                                    version_ref='nptg:v2.1'
                                )
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='naptStop:7000B6310001',
                                        alternative_texts=AlternativeTextsRelStructure(
                                            alternative_text=[
                                                AlternativeText(
                                                    id='naptStop:7000B6310001',
                                                    created=XmlDateTime(2106, 2, 7, 0, 0, 0),
                                                    changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                                    version='11',
                                                    text=MultilingualString(
                                                        lang='ga',
                                                        content=[
                                                            'Béal Cú',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        created=XmlDateTime(2106, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                        version='11',
                                        responsibility_set_ref_attribute='nptgAdminArea:700',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Belcoo',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('-7.87179252976785'),
                                            latitude=Decimal('54.296216555426'),
                                            pos=Pos(
                                                value=[
                                                    608346.0,
                                                    838613.0,
                                                ],
                                                srs_name='ITM'
                                            )
                                        ),
                                        stop_areas=StopAreaRefsRelStructure(
                                            stop_area_ref=[
                                                StopAreaRefStructure(
                                                    value='',
                                                    version='18',
                                                    ref='naptStopArea:852G000052'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Belcoo',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='631001'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                            value='',
                                            ref='nptgLocality:E0822013'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptStop:700000009127',
                                        alternative_texts=AlternativeTextsRelStructure(
                                            alternative_text=[
                                                AlternativeText(
                                                    id='naptStop:7000B6310001',
                                                    created=XmlDateTime(2106, 2, 7, 0, 0, 0),
                                                    changed=XmlDateTime(2016, 2, 7, 6, 28, 16),
                                                    version='0',
                                                    text=MultilingualString(
                                                        lang='ga',
                                                        content=[
                                                            'Dún Geanain',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        created=XmlDateTime(2106, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 2, 7, 6, 28, 16),
                                        version='0',
                                        responsibility_set_ref_attribute='nptgAdminArea:700',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Dungannon',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('-6.77414204945787'),
                                            latitude=Decimal('-6.77414204945787'),
                                            pos=Pos(
                                                value=[
                                                    679402.0,
                                                    862088.0,
                                                ],
                                                srs_name='ITM'
                                            )
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.NOT_TIMING_POINT,
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        request_method_type=RequestMethodTypeEnumeration.NONE_REQUIRED,
                                        at_centre=False
                                    ),
                                    ScheduledStopPoint(
                                        id='naptStop:700000009239',
                                        alternative_texts=AlternativeTextsRelStructure(
                                            alternative_text=[
                                                AlternativeText(
                                                    id='naptStop:700000009239',
                                                    created=XmlDateTime(2106, 2, 7, 0, 0, 0),
                                                    changed=XmlDateTime(2016, 2, 7, 6, 28, 16),
                                                    version='11',
                                                    text=MultilingualString(
                                                        lang='ga',
                                                        content=[
                                                            'Dún Geanain',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        created=XmlDateTime(2106, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 2, 7, 6, 28, 16),
                                        version='11',
                                        responsibility_set_ref_attribute='nptgAdminArea:700',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Dungannon',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('-6.77414204945787'),
                                            latitude=Decimal('54.5010015533382'),
                                            pos=Pos(
                                                value=[
                                                    679402.0,
                                                    862088.0,
                                                ],
                                                srs_name='ITM'
                                            )
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.NOT_TIMING_POINT,
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        request_method_type=RequestMethodTypeEnumeration.HAND_SIGNAL,
                                        at_centre=False
                                    ),
                                ]
                            ),
                            stop_areas=StopAreasInFrameRelStructure(
                                stop_area=[
                                    StopArea(
                                        id='naptStopArea:852G000052',
                                        created=XmlDateTime(2016, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 8, 18, 11, 8, 6),
                                        version='18',
                                        responsibility_set_ref_attribute='nptgAdminArea:852',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Belcoo',
                                            ]
                                        ),
                                        types=TypeOfZoneRefsRelStructure(
                                            type_of_zone_ref=[
                                                TypeOfZoneRef(
                                                    value='',
                                                    version='napt:v2.1',
                                                    ref='napt:StopAreaType@GPBS'
                                                ),
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('-7.871715806'),
                                                latitude=Decimal('54.29618952'),
                                                pos=Pos(
                                                    value=[
                                                        608351.0,
                                                        838610.0,
                                                    ],
                                                    srs_name='ITM'
                                                )
                                            )
                                        ),
                                        parent_stop_area_ref=StopAreaRefStructure(
                                            value='',
                                            version='29',
                                            ref='naptStopArea:852G000056'
                                        )
                                    ),
                                    StopArea(
                                        id='naptStopArea:852G000056',
                                        created=XmlDateTime(2016, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 8, 18, 11, 8, 6),
                                        version='29',
                                        responsibility_set_ref_attribute='nptgAdminArea:852',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Blacklion',
                                            ]
                                        ),
                                        types=TypeOfZoneRefsRelStructure(
                                            type_of_zone_ref=[
                                                TypeOfZoneRef(
                                                    value='',
                                                    version='napt:v2.1',
                                                    ref='napt:StopAreaType@GPBS'
                                                ),
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('-7.876338685'),
                                                latitude=Decimal('54.29137812'),
                                                pos=Pos(
                                                    value=[
                                                        608051.0,
                                                        838074.0,
                                                    ],
                                                    srs_name='ITM'
                                                )
                                            )
                                        )
                                    ),
                                ]
                            )
                        ),
                        SiteFrame(
                            id='epd:IE:NTA:SiteFrame_IE_PI_STOP:NAPTAN-822:napt',
                            data_source_ref_attribute='napt:NTA',
                            version='9.6',
                            responsibility_set_ref_attribute='nptgAdminArea:822',
                            name=MultilingualString(
                                content=[
                                    'Sample Stop and Stop Area data encoded NeTEx - Area 822',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                version='eix:v1.0',
                                ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP:EIRE_NP'
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_codespace_ref=CodespaceRefStructure(
                                    value='',
                                    ref='naptStop_data'
                                ),
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    version='napt:v2.4',
                                    ref='napt:NTA'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='nptgAdminArea:822',
                                    version_ref='nptg:v2.1'
                                )
                            ),
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='naptStopArea:822G000045',
                                        created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                        version='11',
                                        responsibility_set_ref_attribute='nptgAdminArea:822',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Sean McDermott Street\n',
                                            ]
                                        ),
                                        types=TypeOfZoneRefsRelStructure(
                                            type_of_zone_ref=[
                                                TypeOfZoneRef(
                                                    value='',
                                                    version='napt:v2.1',
                                                    ref='napt:StopAreaType@GPBS'
                                                ),
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('-6.257016351'),
                                                latitude=Decimal('53.35278473'),
                                                pos=Pos(
                                                    value=[
                                                        716037.0,
                                                        735035.0,
                                                    ],
                                                    srs_name='ITM'
                                                )
                                            )
                                        ),
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                            value='',
                                            ref='nptgLocality:E0822013'
                                        ),
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='naptStop:8220DB007608',
                                                    created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                                    changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                                    version='11',
                                                    responsibility_set_ref_attribute='nptgAdminArea:822',
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Sean MacDermott Street',
                                                        ]
                                                    ),
                                                    short_name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Sean MacDermott Street',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-6.257225072'),
                                                            latitude=Decimal('53.35282374'),
                                                            pos=Pos(
                                                                value=[
                                                                    716023.0,
                                                                    735039.0,
                                                                ],
                                                                srs_name='ITM'
                                                            )
                                                        )
                                                    ),
                                                    place_types=TypeOfPlaceRefsRelStructure(
                                                        type_of_place_ref=[
                                                            TypeOfPlaceRef(
                                                                value='',
                                                                version='napt:v2.1',
                                                                ref='napt:StopType@BCT'
                                                            ),
                                                            TypeOfPlaceRef(
                                                                value='',
                                                                version='napt:v2.1',
                                                                ref='napt:StopType@MKD'
                                                            ),
                                                        ]
                                                    ),
                                                    transport_mode=AllPublicTransportModesEnumeration.BUS,
                                                    public_code=PublicCodeStructure(
                                                        value='7608'
                                                    ),
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                                Quay(
                                                    id='naptStop:8220DB007590',
                                                    created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                                    changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                                    version='11',
                                                    key_list=KeyList(
                                                        key_value=[
                                                            KeyValueStructure(
                                                                key='UD',
                                                                value='',
                                                                type_of_key='nta:UDRating'
                                                            ),
                                                        ]
                                                    ),
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Marlborough Street',
                                                        ]
                                                    ),
                                                    short_name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Marlborough Stree',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-6.257789724'),
                                                            latitude=Decimal('53.35260728'),
                                                            pos=Pos(
                                                                value=[
                                                                    715986.0,
                                                                    735014.0,
                                                                ],
                                                                srs_name='ITM'
                                                            )
                                                        )
                                                    ),
                                                    place_types=TypeOfPlaceRefsRelStructure(
                                                        type_of_place_ref=[
                                                            TypeOfPlaceRef(
                                                                value='',
                                                                version='napt:v2.1',
                                                                ref='napt:StopType@BCT'
                                                            ),
                                                            TypeOfPlaceRef(
                                                                value='',
                                                                version='napt:v2.1',
                                                                ref='napt:StopType@MKD'
                                                            ),
                                                        ]
                                                    ),
                                                    accessibility_assessment=AccessibilityAssessment(
                                                        id='naptStop:8220DB007590',
                                                        version='11',
                                                        mobility_impaired_access=LimitationStatusEnumeration.TRUE,
                                                        limitations=AccessibilityLimitationsRelStructure(
                                                            accessibility_limitation=AccessibilityLimitation(
                                                                id='naptStop:8220DB007590',
                                                                version='11',
                                                                wheelchair_access=WheelchairAccess(
                                                                    value=LimitationStatusEnumeration.TRUE
                                                                )
                                                            )
                                                        )
                                                    ),
                                                    alternative_names=AlternativeNamesRelStructure(
                                                        alternative_name=[
                                                            AlternativeName(
                                                                id='naptStop:8220DB007590',
                                                                created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                                                changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                                                version='11',
                                                                name=MultilingualString(
                                                                    lang='ga',
                                                                    content=[
                                                                        'Sráid Mhaoilbhríde',
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    transport_mode=AllPublicTransportModesEnumeration.BUS,
                                                    public_code=PublicCodeStructure(
                                                        value='7590'
                                                    ),
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='epd:IE:NTA:ServiceFrame_IE_PI_STOP:NAPTAN-822:napt',
                            data_source_ref_attribute='napt:NTA',
                            version='9.6',
                            responsibility_set_ref_attribute='nptgAdminArea:822',
                            name=MultilingualString(
                                content=[
                                    'Sample Stop and Stop Area data encoded NeTEx - Area 822',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                version='eix:v1.0',
                                ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP:EIRE_NP'
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_codespace_ref=CodespaceRefStructure(
                                    value='',
                                    ref='naptStop_data'
                                ),
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    version='napt:v2.4',
                                    ref='napt:NTA'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='nptgAdminArea:822',
                                    version_ref='nptg:v2.1'
                                )
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='naptStop:8220DB007608',
                                        created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                        version='11',
                                        responsibility_set_ref_attribute='nptgAdminArea:822',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Sean MacDermott Street',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('-6.257225072'),
                                            latitude=Decimal('53.35282374'),
                                            pos=Pos(
                                                value=[
                                                    716023.0,
                                                    735039.0,
                                                ],
                                                srs_name='ITM'
                                            )
                                        ),
                                        stop_areas=StopAreaRefsRelStructure(
                                            stop_area_ref=[
                                                StopAreaRefStructure(
                                                    value='',
                                                    version='11',
                                                    ref='naptStopArea:822G000045'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Sean MacDermott Street',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='7608'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                            value='',
                                            ref='nptgLocality:E0822013'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptStop:8220DB007590',
                                        alternative_texts=AlternativeTextsRelStructure(
                                            alternative_text=[
                                                AlternativeText(
                                                    id='naptStop:8220DB007590',
                                                    version='11',
                                                    text=MultilingualString(
                                                        lang='ga',
                                                        content=[
                                                            'Sráid Mhaoilbhríde',
                                                        ]
                                                    ),
                                                    attribute_name='Name'
                                                ),
                                            ]
                                        ),
                                        created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                        version='11',
                                        responsibility_set_ref_attribute='nptgAdminArea:822',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Marlborough Street',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('-6.257789724'),
                                            latitude=Decimal('53.35260728'),
                                            pos=Pos(
                                                value=[
                                                    715986.0,
                                                    735014.0,
                                                ],
                                                srs_name='ITM'
                                            )
                                        ),
                                        stop_areas=StopAreaRefsRelStructure(
                                            stop_area_ref=[
                                                StopAreaRefStructure(
                                                    value='',
                                                    version='11',
                                                    ref='naptStopArea:822G000045'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Marlborough Stree',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='7590'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                            value='',
                                            ref='nptgLocality:E0822013'
                                        )
                                    ),
                                ]
                            ),
                            stop_areas=StopAreasInFrameRelStructure(
                                stop_area=[
                                    StopArea(
                                        id='naptStopArea:822G000045',
                                        created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                        version='11',
                                        responsibility_set_ref_attribute='nptgAdminArea:822',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Sean McDermott Street\n',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Carlow',
                                            ]
                                        ),
                                        types=TypeOfZoneRefsRelStructure(
                                            type_of_zone_ref=[
                                                TypeOfZoneRef(
                                                    value='',
                                                    version='napt:v2.1',
                                                    ref='napt:StopAreaType@GPBS'
                                                ),
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('-6.257016351'),
                                                latitude=Decimal('53.35278473'),
                                                pos=Pos(
                                                    value=[
                                                        716037.0,
                                                        735035.0,
                                                    ],
                                                    srs_name='ITM'
                                                )
                                            )
                                        )
                                    ),
                                ]
                            )
                        ),
                        SiteFrame(
                            id='epd:IE:NTA:SiteFrame_IE_PI_STOP:NAPTAN-821:napt',
                            data_source_ref_attribute='napt:NTA',
                            version='9.6',
                            responsibility_set_ref_attribute='nptgAdminArea:821',
                            name=MultilingualString(
                                content=[
                                    'Sample Stop and Stop Area data encoded NeTEx - Area 821',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                version='eix:v1.0',
                                ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP:EIRE_NP'
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_codespace_ref=CodespaceRefStructure(
                                    value='',
                                    ref='naptStop_data'
                                ),
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    version='napt:v2.4',
                                    ref='napt:NTA'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='nptgAdminArea:821',
                                    version_ref='nptg:v2.1'
                                )
                            ),
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='naptStop:821G000014',
                                        created=XmlDateTime(1970, 1, 1, 0, 0, 0, 0, 0),
                                        changed=XmlDateTime(2016, 3, 16, 16, 4, 53),
                                        version='8',
                                        responsibility_set_ref_attribute='nptgAdminArea:821',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Carlow Train Station',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Carlow',
                                            ]
                                        ),
                                        types=TypeOfZoneRefsRelStructure(
                                            type_of_zone_ref=[
                                                TypeOfZoneRef(
                                                    value='',
                                                    version='napt:v2.1',
                                                    ref='napt:StopAreaType@GRLS'
                                                ),
                                            ]
                                        ),
                                        entrances=SiteEntrancesRelStructure(
                                            parking_entrance_ref_or_entrance_ref_or_entrance=[
                                                StopPlaceEntrance(
                                                    id='naptStop:260010966@entrance',
                                                    version='11',
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Carlow',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-6.92299054219178'),
                                                            latitude=Decimal('52.840739722848'),
                                                            pos=Pos(
                                                                value=[
                                                                    672559.0,
                                                                    677188.0,
                                                                ],
                                                                srs_name='ITM'
                                                            )
                                                        )
                                                    ),
                                                    transport_mode=AllPublicTransportModesEnumeration.RAIL
                                                ),
                                            ]
                                        ),
                                        stop_place_type=StopTypeEnumeration.ONSTREET_BUS
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='epd:IE:NTA:ServiceFrame_IE_PI_STOP:NAPTAN-821:napt',
                            data_source_ref_attribute='napt:NTA',
                            version='9.6',
                            responsibility_set_ref_attribute='nptgAdminArea:821',
                            name=MultilingualString(
                                content=[
                                    'Sample Stop and Stop Area data encoded NeTEx - Area 821',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                version='eix:v1.0',
                                ref='eix:IE:NTA:TypeOfFrame_IE_PI_STOP:EIRE_NP'
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_codespace_ref=CodespaceRefStructure(
                                    value='',
                                    ref='naptStop_data'
                                ),
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    version='napt:v2.4',
                                    ref='napt:NTA'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='nptgAdminArea:821',
                                    version_ref='nptg:v2.1'
                                )
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='naptStopArea:7000B6310001',
                                        created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                        version='11',
                                        responsibility_set_ref_attribute='nptgAdminArea:821',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Carlow Train Station',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('-6.92299054219178'),
                                            latitude=Decimal('52.840739722848'),
                                            pos=Pos(
                                                value=[
                                                    672559.0,
                                                    677188.0,
                                                ],
                                                srs_name='ITM'
                                            )
                                        ),
                                        stop_areas=StopAreaRefsRelStructure(
                                            stop_area_ref=[
                                                StopAreaRefStructure(
                                                    value='',
                                                    version='11',
                                                    ref='naptStopArea:7000B6310001'
                                                ),
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Carlow',
                                            ]
                                        ),
                                        stop_type=StopTypeEnumeration.RAIL_STATION
                                    ),
                                ]
                            ),
                            stop_areas=StopAreasInFrameRelStructure(
                                stop_area=[
                                    StopArea(
                                        id='naptStopArea:7000B6310001',
                                        created=XmlDateTime(2006, 2, 7, 0, 0, 0),
                                        changed=XmlDateTime(2016, 1, 14, 18, 3, 22),
                                        version='11',
                                        responsibility_set_ref_attribute='nptgAdminArea:821',
                                        name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Carlow Train Station',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Carlow',
                                            ]
                                        ),
                                        types=TypeOfZoneRefsRelStructure(

                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('-6.92299054219178'),
                                                latitude=Decimal('52.840739722848'),
                                                pos=Pos(
                                                    value=[
                                                        672559.0,
                                                        677188.0,
                                                    ],
                                                    srs_name='ITM'
                                                )
                                            )
                                        )
                                    ),
                                ]
                            )
                        ),
                    ]
                )
            ),
            CompositeFrame(
                id='eix:IE:NTA:TypeOfFrame_IE_PI_METADATA_OFFER:EIRENP:eix',
                validity_conditions_or_valid_between=[
                    ValidBetween(
                        from_date=XmlDateTime(2019, 5, 1, 0, 0, 0),
                        to_date=XmlDateTime(2022, 12, 31, 12, 0, 0)
                    ),
                ],
                data_source_ref_attribute='eix:NTA',
                version='eix:v1.0',
                responsibility_set_ref_attribute='eix:EIX_metadata',
                name=MultilingualString(
                    content=[
                        'Irish EIRENP Passenger Information Profile common resources',
                    ]
                ),
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    version='eix:v1.0',
                    ref='eix:IE:NTA:TypeOfFrame_IE_PI_METADATA_OFFER:EIRE_NP'
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='eix_metadata'
                    ),
                    default_data_source_ref=DataSourceRefStructure(
                        value='',
                        version='eix:v1.0',
                        ref='eix:NTA'
                    ),
                    default_responsibility_set_ref=ResponsibilitySetRefStructure(
                        value='',
                        version='eix:v1.0',
                        ref='eix:EIX_metadata'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='eix:IE:NTA:ResourceFrame_IE_PI_METADATA_FRAMES:EIREN_NP',
                            data_source_ref_attribute='eix:NTA',
                            version='eix:v1.0',
                            responsibility_set_ref_attribute='eix:EIX_metadata',
                            name=MultilingualString(
                                content=[
                                    'Irish EIRENP  Fare profile Frame types and codepaces',
                                ]
                            ),
                            codespaces=CodespacesRelStructure(
                                codespace_ref_or_codespace=[
                                    Codespace(
                                        id='eix_metadata',
                                        xmlns='eix',
                                        xmlns_url='netex.ie/eix',
                                        description=MultilingualString(
                                            content=[
                                                'Irish  Profile metadata',
                                            ]
                                        )
                                    ),
                                    Codespace(
                                        id='epd_data',
                                        xmlns='epd',
                                        xmlns_url='http://fnetex-cen.eu/epd',
                                        description=MultilingualString(
                                            content=[
                                                'European Passenger Information profile data -use for Irish frame names',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            data_sources=DataSourcesInFrameRelStructure(
                                data_source=[
                                    DataSource(
                                        id='eix:NTA',
                                        version='eix:v1.0',
                                        email='standards@netex.org.uk'
                                    ),
                                ]
                            ),
                            responsibility_sets=ResponsibilitySetsInFrameRelStructure(
                                responsibility_set=[
                                    ResponsibilitySet(
                                        id='eix:EIX_metadata',
                                        version='eix:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Common',
                                            ]
                                        ),
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='eix:EIX_metadata:NTA',
                                                    version='eix:v1.0',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.CREATES,
                                                        DataRoleTypeEnumeration.DISTRIBUTES,
                                                    ],
                                                    stakeholder_role_type=[
                                                        StakeholderRoleTypeEnumeration.DATA_REGISTRAR,
                                                    ],
                                                    responsible_organisation_ref=OrganisationRefStructure(
                                                        value='',
                                                        ref='nptg:NTA',
                                                        version_ref='nptg:v2.1'
                                                    ),
                                                    responsible_area_ref=AdministrativeZoneRefStructure(
                                                        value='',
                                                        ref='nptgRegion:EIRE',
                                                        version_ref='nptg:v2.1'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    ValueSet(
                                        id='eix:Types_of_Specific_Frame_Basic',
                                        version='eix:1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of EIRENP Specific  Frame Basic ',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_COMMON:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish EIRENP  common Local resources',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.RESOURCE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_CALENDAR:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish EIRENP  Service calendar',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.SERVICE_CALENDAR_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_STOP:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish EIRENP Stops: NapTAN Stop Place  and NPTG Locations Frame',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.SITE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_NETWORK:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish EIRENP Network',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.SERVICE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_TIMETABLE:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish EIRENP Tietable: N',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.TIMETABLE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_METADATA:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish Bus Profile common resources',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.RESOURCE_FRAME
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FRAME
                                    ),
                                    ValueSet(
                                        id='eix:Types_of_Offer_Frame_Basic',
                                        version='eix::v2.4',
                                        name=MultilingualString(
                                            content=[
                                                'Types of Irish Offer Frame',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_STOP_OFFER:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish EIRENP   composite container STOP OFFER',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.COMPOSITE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_LINE_OFFER:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish EIRENP   composite container LINE OFFER',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.COMPOSITE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_NETWORK_OFFER:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish EIRENP   composite container LINE OFFER',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.COMPOSITE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_METADATA_OFFER:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish EIRENP composite used to group other Irish metadta',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.COMPOSITE_FRAME
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FRAME
                                    ),
                                    ValueSet(
                                        id='eix:Types_of_Specific_Frame_for_Fares',
                                        version='eix:1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of EIRENP Specific  Frame',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_FARE_COMMON:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish Bus Profile fare common paramaters',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.FARE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_FARE_NETWORK:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish Bus Profile fare network',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.SERVICE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_FARE_PRODUCT:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish EIRENP Fare Porducts Frame',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.FARE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_FARE_PRICE:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish EIRENP Fare Prices Frame',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.FARE_FRAME
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FRAME
                                    ),
                                    ValueSet(
                                        id='eix:Types_of_Offer_Frame_for_Fares',
                                        version='eix:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of Irish Offer Frame',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_STOP_FARE_OFFER:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish EIRENP   composite container STOP OFFER',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.COMPOSITE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_LINE_FARE_OFFER:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish EIRENP   composite container LINE OFFER',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.COMPOSITE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_NETWORK_FARE_OFFER:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish EIRENP   composite container NETWORK OFFER',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.COMPOSITE_FRAME
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FRAME
                                    ),
                                    ValueSet(
                                        id='eix:Types_of_Transaction_Frame',
                                        version='eix:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of Irish Trasnaction  Frame',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFrame(
                                                    id='eix:IE:NTA:TypeOfFrame_IE_PI_FARE_TRANSACTIONS:EIRE_NP',
                                                    version='eix:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Irish Bus Profile Operator sample transactions',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.SALES_TRANSACTION_FRAME
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FRAME
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='eix:IE:NTA:ResourceFrame_IE_PI_METADATA:NaPTAN:napt',
                            validity_conditions_or_valid_between=[
                                ValidBetween(
                                    from_date=XmlDateTime(2005, 1, 1, 0, 0, 0)
                                ),
                            ],
                            data_source_ref_attribute='napt:NTA',
                            version='napt:v2.4',
                            responsibility_set_ref_attribute='napt:NaPTAN_metadata',
                            name=MultilingualString(
                                content=[
                                    'Static NaPTAN code values',
                                ]
                            ),
                            description=MultilingualString(
                                content=[
                                    'This frame contains code  values used to validate NaPTAN data.',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                version='eix:v1.0',
                                ref='eix:IE:NTA:TypeOfFrame_IE_PI_METADATA:EIRE_NP'
                            ),
                            codespaces=CodespacesRelStructure(
                                codespace_ref_or_codespace=[
                                    Codespace(
                                        id='napt_metadata',
                                        xmlns='napt',
                                        xmlns_url='http://www.naptan.org.uk',
                                        description=MultilingualString(
                                            content=[
                                                'Irish National Public Transport Access Nodes     codes',
                                            ]
                                        )
                                    ),
                                    Codespace(
                                        id='naptStop_data',
                                        xmlns='naptStop',
                                        xmlns_url='http://www.naptan.org.uk/stops',
                                        description=MultilingualString(
                                            content=[
                                                'Irish National Public Transport Access Nodes: Stops.',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_codespace_ref=CodespaceRefStructure(
                                    value='',
                                    ref='napt_metadata'
                                ),
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    version='napt:v2.4',
                                    ref='napt:NTA'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    version='napt:v2.4',
                                    ref='napt:NaPTAN_metadata'
                                )
                            ),
                            data_sources=DataSourcesInFrameRelStructure(
                                data_source=[
                                    DataSource(
                                        id='napt:NTA',
                                        version='napt:v2.4',
                                        email='standards@nationaltransportauthority.ie'
                                    ),
                                ]
                            ),
                            responsibility_sets=ResponsibilitySetsInFrameRelStructure(
                                responsibility_set=[
                                    ResponsibilitySet(
                                        id='napt:NaPTAN_metadata',
                                        version='napt:v2.4',
                                        name=MultilingualString(
                                            content=[
                                                'Common',
                                            ]
                                        ),
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='napt:NaPTAN_metadata',
                                                    version='napt:v2.4',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.CREATES,
                                                        DataRoleTypeEnumeration.DISTRIBUTES,
                                                    ],
                                                    stakeholder_role_type=[
                                                        StakeholderRoleTypeEnumeration.DATA_REGISTRAR,
                                                    ],
                                                    responsible_organisation_ref=OrganisationRefStructure(
                                                        value='',
                                                        version='nptg:v2.1',
                                                        ref='nptg:NTA'
                                                    ),
                                                    responsible_area_ref=TransportAdministrativeZoneRefStructure(
                                                        value='Irish ',
                                                        ref='nptgRegion:EIRE',
                                                        version_ref='0'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ResponsibilitySet(
                                        id='napt:stop_data',
                                        version='napt:v2.4',
                                        name=MultilingualString(
                                            content=[
                                                'Common',
                                            ]
                                        ),
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='napt:naptan_data',
                                                    version='napt:v2.4',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.CREATES,
                                                        DataRoleTypeEnumeration.DISTRIBUTES,
                                                    ],
                                                    stakeholder_role_type=[
                                                        StakeholderRoleTypeEnumeration.OTHER,
                                                    ],
                                                    responsible_organisation_ref=OrganisationRefStructure(
                                                        value='',
                                                        version='nptg:v2.1',
                                                        ref='nptg:NTA'
                                                    ),
                                                    responsible_area_ref=TransportAdministrativeZoneRefStructure(
                                                        value='Irish ',
                                                        ref='nptgRegion:EIRE',
                                                        version_ref='0'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    ValueSet(
                                        id='napt:NaPTAN_Stop_Classifications_StopPlace',
                                        version='napt:v2.4',
                                        name=MultilingualString(
                                            content=[
                                                'NaPTan Stop StopClassifications',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfPlace(
                                                    id='napt:StopType@BST',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            ' Bus Station Access ARea.',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@AIR',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Airport   ',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@FER',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Ferry Terminal     ',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@RLY',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Rail Station  ',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@MET',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Metro Station',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@LCB',
                                                    version='napt:v2.4',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Lift Station',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_PLACE
                                    ),
                                    ValueSet(
                                        id='napt:NaPTAN_Stop_Classifications_StopPlaceEntrance',
                                        version='napt:v2.4',
                                        name=MultilingualString(
                                            content=[
                                                'NaPTan Stop StopClassifications',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfPlace(
                                                    id='napt:StopType@BSE',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Bus Station Entrance',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@FTD',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Ferry Terminal   Entrance ',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@RSE',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Rail Station Entrance',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@TMU',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Metro Station Entrance',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@LSE',
                                                    version='napt:v2.4',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Lift Station Entrance',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_PLACE
                                    ),
                                    ValueSet(
                                        id='napt:NaPTAN_Stop_Classifications_Quay',
                                        version='napt:v2.4',
                                        name=MultilingualString(
                                            content=[
                                                'NaPTan Stop StopClassifications',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfPlace(
                                                    id='napt:StopType@BCT',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Naptan Bus COach Tram stop on street ',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@BCS',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            ' Bus / Coach bay / stand / stance within Bus / Coach Stations.',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@BCQ',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            ' Variabel Bay.',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@GAT',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Airside Gate ',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@FBT',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Ferry Berth',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@RPL',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Rail Platform',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@PLT',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Metro Platform',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@LPL',
                                                    version='napt:v2.4',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Lift Station  Platform',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@TXR',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Taxi Rank',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@STR',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Shared Taxi Rank',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@SDA',
                                                    version='napt:v2.4',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Set Down Area',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_PLACE
                                    ),
                                    ValueSet(
                                        id='napt:NaPTAN_Bus_Stop_Types',
                                        version='napt:v2.4',
                                        name=MultilingualString(
                                            content=[
                                                'NapTAn STope Types   s',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfPlace(
                                                    id='napt:StopType@MKD',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Marked stopr',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@HAR',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Hail and Ride',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@CUS',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'stom (unmarked, or only marked on road).',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='napt:StopType@FLX',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Unmarked stop ',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_PLACE
                                    ),
                                    ValueSet(
                                        id='napt:NaPTAN_StopArea_Classifications',
                                        version='napt:v2.4',
                                        name=MultilingualString(
                                            content=[
                                                'NaPTan Stop StopClassifications',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfZone(
                                                    id='napt:StopAreaType@GPBS',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Paired on-street Bus / Coach / Tram stops.',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='napt:StopAreaType@GCLS',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Clustered on-street Bus / Coach / Tram stops.',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='napt:StopAreaType@GAIR',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Airport Building.',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='napt:StopAreaType@GBCS',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Bus / Coach Station.',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='napt:StopAreaType@GFTD',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Ferry Terminal / Dock Building.',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='napt:StopAreaType@GTMU',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Tram / Metro / Underground Station.',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='napt:StopAreaType@GRLS',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Railway station.',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='napt:StopAreaType@GMLT',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Multimode Interchange.',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='napt:StopAreaType@GOTH',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Other Structure.',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='napt:StopAreaType@GCCH',
                                                    version='napt:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Coach Service Coverage.',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='napt:StopAreaType@GLCB',
                                                    version='napt:v2.4',
                                                    name=MultilingualString(
                                                        content=[
                                                            ' Lift or Cablecar station (+NaPT v2.4)',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_ZONE
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='eix:IE:NTA:ResourceFrame_IE_PI_METADATA:NPTG:nptg',
                            validity_conditions_or_valid_between=[
                                ValidBetween(
                                    from_date=XmlDateTime(2004, 1, 1, 0, 0, 0)
                                ),
                            ],
                            data_source_ref_attribute='nptg:NTA',
                            version='nptg:v2.1',
                            responsibility_set_ref_attribute='nptg:NPTG_metadata',
                            name=MultilingualString(
                                content=[
                                    'Static code values for Irish NPTG data',
                                ]
                            ),
                            description=MultilingualString(
                                content=[
                                    'This frame contains code  valuesused to validate the NPTG',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                version='eix:v1.0',
                                ref='eix:IE:NTA:TypeOfFrame_IE_PI_METADATA:EIRE_NP'
                            ),
                            codespaces=CodespacesRelStructure(
                                codespace_ref_or_codespace=[
                                    Codespace(
                                        id='nptg_metadata',
                                        xmlns='nptg',
                                        xmlns_url='http://www.nptg.org.uk/nptg',
                                        description=MultilingualString(
                                            content=[
                                                'Irish National Public Transport gazetteer     fixed codes.   .',
                                            ]
                                        )
                                    ),
                                    Codespace(
                                        id='nptgLocality_data',
                                        xmlns='nptgLocality',
                                        xmlns_url='http://nptg.org.uk/locations',
                                        description=MultilingualString(
                                            content=[
                                                'National Public Transport gazetteer locations',
                                            ]
                                        )
                                    ),
                                    Codespace(
                                        id='nptgTariffZone_data',
                                        xmlns='nptgTariffZone',
                                        xmlns_url='http://nptg.org.uk/tariffZones',
                                        description=MultilingualString(
                                            content=[
                                                'National Public Transport gazetteer plus bus zones',
                                            ]
                                        )
                                    ),
                                    Codespace(
                                        id='nptgAdminArea_data',
                                        xmlns='nptgAdminArea',
                                        xmlns_url='http://www.nptg.org.uk/adminAreas',
                                        description=MultilingualString(
                                            content=[
                                                'Irish National Public Transport gazetteer. Codes of administrative areas, are unique within the Irish .',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_codespace_ref=CodespaceRefStructure(
                                    value='',
                                    ref='nptg_metadata'
                                ),
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    version='nptg:v2.1',
                                    ref='nptg:NTA'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    version='nptg:v2.1',
                                    ref='nptg:NPTG_metadata'
                                )
                            ),
                            data_sources=DataSourcesInFrameRelStructure(
                                data_source=[
                                    DataSource(
                                        id='nptg:NTA',
                                        version='nptg:v2.1',
                                        email='standards@nationtransportauthority.ie'
                                    ),
                                ]
                            ),
                            responsibility_sets=ResponsibilitySetsInFrameRelStructure(
                                responsibility_set=[
                                    ResponsibilitySet(
                                        id='nptg:NPTG_metadata',
                                        version='nptg:v2.1',
                                        name=MultilingualString(
                                            content=[
                                                'Common',
                                            ]
                                        ),
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='nptg:NPTG_metadata',
                                                    version='nptg:v2.1',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.CREATES,
                                                        DataRoleTypeEnumeration.DISTRIBUTES,
                                                    ],
                                                    stakeholder_role_type=[
                                                        StakeholderRoleTypeEnumeration.DATA_REGISTRAR,
                                                    ],
                                                    responsible_organisation_ref=OrganisationRefStructure(
                                                        value='',
                                                        version='nptg:v2.1',
                                                        ref='nptg:NTA'
                                                    ),
                                                    responsible_area_ref=TransportAdministrativeZoneRefStructure(
                                                        value='Irish ',
                                                        ref='nptgRegion:IE',
                                                        version_ref='0'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ResponsibilitySet(
                                        id='nptg:NPTG_data',
                                        version='nptg:v2.1',
                                        name=MultilingualString(
                                            content=[
                                                'Common',
                                            ]
                                        ),
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='nptg:NPTG_data',
                                                    version='nptg:v2.1',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.CREATES,
                                                        DataRoleTypeEnumeration.DISTRIBUTES,
                                                    ],
                                                    stakeholder_role_type=[
                                                        StakeholderRoleTypeEnumeration.ENTITY_LEGAL_OWNERSHIP,
                                                    ],
                                                    responsible_organisation_ref=OrganisationRefStructure(
                                                        value='',
                                                        version='nptg:v2.1',
                                                        ref='nptg:NTA'
                                                    ),
                                                    responsible_area_ref=AdministrativeZoneRefStructure(
                                                        value='TODO',
                                                        ref='nptg:IE'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    ValueSet(
                                        id='nptg:IE_NPTG_profile@Types_of_frame',
                                        version='nptg:v2.1',
                                        name=MultilingualString(
                                            content=[
                                                'Types of frame for Irish NKTG profile',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFrame(
                                                    id='nptg:IE_NPTG_profile_payload',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'NPTG Locations and  Tariff Zones Frame',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.SITE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='nptg:IE_NPTG_profile_admin_context',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'NPTG Admin areas for NPTG ',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.RESOURCE_FRAME
                                                    ),
                                                    modification_set=ModificationSetEnumeration.ALL
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FRAME
                                    ),
                                    ValueSet(
                                        id='nptg:IE_NPTG_profile@Place_types',
                                        version='nptg:v2.1',
                                        name=MultilingualString(
                                            content=[
                                                'NPTG Place Types   s',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfPlace(
                                                    id='nptg:SourceLocalityType@Lo',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'NPTG Source Loc  = Lo',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='nptg:SourceLocalityType@Co',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'NPTG Source Loc  = Co',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='nptg:SourceLocalityType@Pa',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'NPTG Source Loc  = Pa',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='nptg:SourceLocalityType@ar',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'NPTG Source Loc  = ar',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='nptg:SourceLocalityType@Add',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'NPTG Source Loc  = Add',
                                                        ]
                                                    )
                                                ),
                                                TypeOfPlace(
                                                    id='nptg:SourceLocalityType@U',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'NPTG Source Loc  = U',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_PLACE
                                    ),
                                    ValueSet(
                                        id='nptg:IE_NPTG_profile@Organisation_part_types',
                                        version='nptg:v2.1',
                                        name=MultilingualString(
                                            content=[
                                                'NPTG Organisation Part Types   s',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfZone(
                                                    id='nptg:Region',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'An NPTG Region',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='nptg:AdministrativeArea@National',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'An NPTG Administrative Area with National scope (e.g. 910, 920 etc)',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='nptg:AdministrativeArea@Local',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'An NPTG Administrative Area with Local scope',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='nptg:NptgDistrict',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'An NPTG District',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='nptg:NptgLocality',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'An NPTG Locality',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='nptg:PlusBusZone',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'An PlusBus Tariff Zone',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_ZONE
                                    ),
                                    ValueSet(
                                        id='nptg:IE_NPTG_profile@Sms_codes',
                                        version='nptg:v2.1',
                                        name=MultilingualString(
                                            content=[
                                                'NPTG Codespace Assignment Types',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfCodespaceAssignment(
                                                    id='nptg:naptan_prefix',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'NPTG Stop prefix',
                                                        ]
                                                    )
                                                ),
                                                TypeOfCodespaceAssignment(
                                                    id='nptg:naptan_sms',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'NPTG  Stop SMS prefix',
                                                        ]
                                                    )
                                                ),
                                                TypeOfCodespaceAssignment(
                                                    id='nptg:naptan_cleardown',
                                                    version='nptg:v2.1',
                                                    name=MultilingualString(
                                                        content=[
                                                            'NPTG  stop cleardown range  ',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_CODESPACE_ASSIGNMENT
                                    ),
                                ]
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    GeneralOrganisation(
                                        id='nptg:NTA',
                                        version='nptg:v2.1',
                                        responsibility_set_ref_attribute='nptg:NPTG',
                                        name=MultilingualString(
                                            content=[
                                                'Irish National Transport Authority',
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
    ),
    version='1.1'
)
