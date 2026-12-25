from decimal import Decimal
from netex.models.all_modes_enumeration import AllModesEnumeration
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.class_in_frame_ref import ClassInFrameRef
from netex.models.class_ref_structure import ClassRefStructure
from netex.models.classes_in_repository_rel_structure import ClassesInRepositoryRelStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contact_structure import ContactStructure
from netex.models.country_ref import CountryRef
from netex.models.covered_enumeration import CoveredEnumeration
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_source import DataSource
from netex.models.data_source_ref_structure import DataSourceRefStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.general_version_frame_structure import GeneralFrame
from netex.models.general_version_frame_structure import GeneralFrameMembersRelStructure
from netex.models.locale_structure import LocaleStructure
from netex.models.location_structure_2 import LocationStructure2
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisation_type_enumeration import OrganisationTypeEnumeration
from netex.models.participant_ref import ParticipantRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.quay import Quay
from netex.models.quay_ref import QuayRef
from netex.models.quay_type_enumeration import QuayTypeEnumeration
from netex.models.quays_rel_structure import QuaysRelStructure
from netex.models.responsibility_set_ref_structure import ResponsibilitySetRefStructure
from netex.models.road_address import RoadAddress
from netex.models.simple_point_version_structure import SimplePointVersionStructure
from netex.models.site_ref_structure import SiteRefStructure
from netex.models.stop_place import StopPlace
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.topographic_place import TopographicPlace
from netex.models.topographic_place_descriptor_versioned_child_structure import TopographicPlaceDescriptorVersionedChildStructure
from netex.models.topographic_place_ref import TopographicPlaceRef
from netex.models.topographic_place_ref_structure import TopographicPlaceRefStructure
from netex.models.topographic_place_refs_rel_structure import TopographicPlaceRefsRelStructure
from netex.models.topographic_place_type_enumeration import TopographicPlaceTypeEnumeration
from netex.models.transport_organisation_version_structure import TransportOrganisationVersionStructure
from netex.models.type_of_frame_ref import TypeOfFrameRef
from netex.models.type_of_place_ref import TypeOfPlaceRef
from netex.models.type_of_place_refs_rel_structure import TypeOfPlaceRefsRelStructure
from netex.models.types_of_frame_rel_structure import TypeOfFrame
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2015, 4, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='AURIGE001'
    ),
    publication_refresh_interval=XmlDuration("P1Y"),
    description=MultilingualString(
        content=[
            "Exemple de l'arrêt Le Corbusier a Guyancourt (cartie Villaroy, réseau SQYBUS)",
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='AURIGE:CompositeFrame:myFrame01:LOC',
                created=XmlDateTime(2015, 4, 17, 9, 30, 47, 0, 0),
                version='1',
                name=MultilingualString(
                    content=[
                        'Arret Le Courbusier SQYBUS',
                    ]
                ),
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    ref='NETEX_FRANCE'
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='AURIGE:Codespace:Aurige:LOC',
                            xmlns='AURIGE',
                            xmlns_url='http://www.aurigetech.com',
                            description=MultilingualString(
                                content=[
                                    "Namesapce des données d'exemple produites par AURIGE",
                                ]
                            )
                        ),
                        Codespace(
                            id='INSEE:Codespace:Insee',
                            xmlns='INSEE',
                            xmlns_url='http://www.insee.fr/fr/methodes/nomenclatures/cog/',
                            description=MultilingualString(
                                content=[
                                    'Namesapce des identifiant des zones administratives',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='AURIGE:Codespace:Aurige:LOC'
                    ),
                    default_data_source_ref=DataSourceRefStructure(
                        value='',
                        ref='AURIGE:Datasource:Aurige:LOC'
                    ),
                    default_responsibility_set_ref=ResponsibilitySetRefStructure(
                        value='',
                        ref='AURIGE:ResponsibilitySet:001:LOC'
                    ),
                    default_locale=LocaleStructure(
                        time_zone_offset=Decimal(-1),
                        summer_time_zone_offset=Decimal(-2),
                        default_language='fr'
                    ),
                    default_location_system='EPSG:4326'
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        GeneralFrame(
                            id='AURIGE:TypeOfFrame:NETEX_COMMUN-Le-Corbusier:LOC',
                            version='001',
                            name=MultilingualString(
                                content=[
                                    'Frame NETEX_COMMUN Le Corbusier',
                                ]
                            ),
                            description=MultilingualString(
                                content=[
                                    "Frame NETEX_COMMUN pour l'exemple d'arrêt Le Corbusier",
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='version="1.01:FR-NETEX_COMMUN-1.0"',
                                ref='FR:TypeOfFrame:NETEX_COMMUN'
                            ),
                            members=GeneralFrameMembersRelStructure(
                                choice=[
                                    TypeOfFrame(
                                        id='FR:TypeOfFrame:NETEX_COMMUN',
                                        version='1.01:FR-NETEX_COMMUN-1.0',
                                        name=MultilingualString(
                                            content=[
                                                'NETEX_COMMUN',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Profil d’échange français NETEX_COMMUN',
                                            ]
                                        ),
                                        frame_class_ref=ClassRefStructure(
                                            value='',
                                            name_of_class=NameOfClass.COMPOSITE_FRAME
                                        ),
                                        classes=ClassesInRepositoryRelStructure(
                                            class_in_frame_ref_or_class_in_frame=[
                                                ClassInFrameRef(
                                                    value='',
                                                    name_of_class=NameOfClass.VALIDITY_CONDITION
                                                ),
                                                ClassInFrameRef(
                                                    value='',
                                                    name_of_class=NameOfClass.ALTERNATIVE_NAME
                                                ),
                                                ClassInFrameRef(
                                                    value='',
                                                    name_of_class=NameOfClass.NOTICE
                                                ),
                                                ClassInFrameRef(
                                                    value='',
                                                    name_of_class=NameOfClass.NOTICE_ASSIGNMENT
                                                ),
                                                ClassInFrameRef(
                                                    value='',
                                                    name_of_class=NameOfClass.RESPONSIBILITY_ROLE_ASSIGNMENT
                                                ),
                                                ClassInFrameRef(
                                                    value='',
                                                    name_of_class=NameOfClass.DATA_SOURCE
                                                ),
                                                ClassInFrameRef(
                                                    value='',
                                                    name_of_class=NameOfClass.ORGANISATION
                                                ),
                                                ClassInFrameRef(
                                                    value='',
                                                    name_of_class=NameOfClass.POINT_PROJECTION
                                                ),
                                                ClassInFrameRef(
                                                    value='',
                                                    name_of_class=NameOfClass.ZONE_PROJECTION
                                                ),
                                                ClassInFrameRef(
                                                    value='',
                                                    name_of_class=NameOfClass.TYPE_OF_FRAME
                                                ),
                                                ClassInFrameRef(
                                                    value='',
                                                    name_of_class=NameOfClass.TYPE_OF_VALUE
                                                ),
                                            ]
                                        )
                                    ),
                                    TypeOfFrame(
                                        id='FR:TypeOfFrame:NETEX_ARRET',
                                        version='1.01:FR-NETEX_ARRET-1.0',
                                        name=MultilingualString(
                                            content=[
                                                'NETEX_COMMUN',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Profil d’échange français NETEX_ARRET',
                                            ]
                                        ),
                                        frame_class_ref=ClassRefStructure(
                                            value='',
                                            name_of_class=NameOfClass.COMPOSITE_FRAME
                                        ),
                                        classes=ClassesInRepositoryRelStructure(
                                            class_in_frame_ref_or_class_in_frame=[
                                                ClassInFrameRef(
                                                    value='',
                                                    name_of_class=NameOfClass.STOP_PLACE
                                                ),
                                                ClassInFrameRef(
                                                    value='',
                                                    name_of_class=NameOfClass.QUAY
                                                ),
                                                ClassInFrameRef(
                                                    value='',
                                                    name_of_class=NameOfClass.TOPOGRAPHIC_PLACE
                                                ),
                                                ClassInFrameRef(
                                                    value='',
                                                    name_of_class=NameOfClass.STOP_PLACE_ENTRANCE
                                                ),
                                                ClassInFrameRef(
                                                    value='',
                                                    name_of_class=NameOfClass.GENERAL_GROUP_OF_ENTITIES
                                                ),
                                            ]
                                        )
                                    ),
                                    DataSource(
                                        id='AURIGE:Datasource:Aurige:LOC',
                                        version='001'
                                    ),
                                    Operator(
                                        id='AURIGE:Operator:768:LOC',
                                        version='001',
                                        company_number='768',
                                        name=MultilingualString(
                                            content=[
                                                'SQYBUS',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                "Le réseau Sqybus est le nom du réseau d'autobus urbains de Saint-Quentin-en-Yvelines (Yvelines), exploité par Cars Perrier (filiale à 100 % de RATP Dev, elle-même étant une des filiales du Groupe RATP), par Hourtoule et par la SAVAC. Le réseau Sqybus est le premier réseau urbain d’Île-de-France en dehors de Paris",
                                            ]
                                        ),
                                        contact_details=ContactStructure(
                                            phone='+33 1 30 13 96 70',
                                            url='http://www.sqybus.fr/'
                                        ),
                                        organisation_type=[
                                            OrganisationTypeEnumeration.OPERATOR,
                                        ],
                                        address=TransportOrganisationVersionStructure.Address(
                                            address_line1=MultilingualString(
                                                content=[
                                                    '9 avenue Jean Pierre Timbaud',
                                                ]
                                            ),
                                            address_line2=MultilingualString(
                                                content=[
                                                    'ZAI des Bruyères',
                                                ]
                                            ),
                                            town=MultilingualString(
                                                content=[
                                                    'Trappes',
                                                ]
                                            ),
                                            post_code='78197'
                                        ),
                                        primary_mode=AllModesEnumeration.BUS
                                    ),
                                    TopographicPlace(
                                        id='INSEE:TopographicPlace:78297',
                                        version='any',
                                        place_types=TypeOfPlaceRefsRelStructure(
                                            type_of_place_ref=[
                                                TypeOfPlaceRef(
                                                    value='',
                                                    ref='town'
                                                ),
                                            ]
                                        ),
                                        descriptor=TopographicPlaceDescriptorVersionedChildStructure(
                                            name=MultilingualString(
                                                content=[
                                                    'Guyancourt',
                                                ]
                                            )
                                        ),
                                        topographic_place_type=TopographicPlaceTypeEnumeration.TOWN,
                                        country_ref=CountryRef(
                                            value='FR'
                                        ),
                                        contained_in=TopographicPlaceRefsRelStructure(
                                            topographic_place_ref=[
                                                TopographicPlaceRefStructure(
                                                    value='',
                                                    ref='INSEE:TopographicPlace:247800451'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        GeneralFrame(
                            id='AURIGE:TypeOfFrame:NETEX_ARRET-Le-Corbusier:LOC',
                            version='001',
                            name=MultilingualString(
                                content=[
                                    'Frame NETEX_ARRET Le Corbusier',
                                ]
                            ),
                            description=MultilingualString(
                                content=[
                                    "Frame NETEX_ARRET pour l'exemple d'arrêt Le Corbusier",
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='version="1.01:FR-NETEX_ARRET-1.0"',
                                ref='FR:TypeOfFrame:NETEX_ARRET'
                            ),
                            members=GeneralFrameMembersRelStructure(
                                choice=[
                                    StopPlace(
                                        id='FR:78197:StopPlace:00004:LOC',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'Jules Michelet',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                "Lieu d'arrêt monomodal Jules Michelet",
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('2.071341'),
                                                latitude=Decimal('48.766715'),
                                                id='AURIGE:Location:00011:LOC'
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
                                        road_address=RoadAddress(
                                            id='AURIGE:RoadAddress:address11:LOC',
                                            version='any',
                                            road_name=MultilingualString(
                                                content=[
                                                    'Rue Le Corbusier',
                                                ]
                                            )
                                        ),
                                        landmark=MultilingualString(
                                            content=[
                                                "Face à l'école maternelle Jeanne Moreau",
                                            ]
                                        ),
                                        topographic_place_ref_or_topographic_place_view=TopographicPlaceRef(
                                            value='',
                                            ref='INSEE:TopographicPlace:78297'
                                        ),
                                        choice=OperatorRef(
                                            value='',
                                            version='001',
                                            ref='AURIGE:Operator:768:LOC'
                                        ),
                                        parent_site_ref=SiteRefStructure(
                                            value='',
                                            version='001',
                                            ref='FR:78197:StopPlace:00001:LOC'
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        stop_place_type=StopTypeEnumeration.ONSTREET_BUS,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                QuayRef(
                                                    value='',
                                                    version='001',
                                                    ref='AURIGE:Quay:008:LOC'
                                                ),
                                                QuayRef(
                                                    value='',
                                                    version='001',
                                                    ref='AURIGE:Quay:008:LOC'
                                                ),
                                            ]
                                        )
                                    ),
                                    Quay(
                                        id='AURIGE:Quay:008:LOC',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'Jules Michelet',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('2.071200'),
                                                latitude=Decimal('48.766692'),
                                                id='AURIGE:Location:00012:LOC'
                                            )
                                        ),
                                        image='https://www.google.fr/maps/@48.766704,2.071324,3a,75y,270.06h,77.09t/data=!3m6!1e1!3m4!1sUOb6MNpVtgseVPnSYQEjlw!2e0!7i13312!8i6656',
                                        road_address=RoadAddress(
                                            id='AURIGE:RoadAddress:address12:LOC',
                                            version='any',
                                            road_name=MultilingualString(
                                                content=[
                                                    'Rue Le Corbusier',
                                                ]
                                            )
                                        ),
                                        landmark=MultilingualString(
                                            content=[
                                                "Face à l'école maternelle Jeanne Moreau, coté pair (coté de l'école)",
                                            ]
                                        ),
                                        covered=CoveredEnumeration.COVERED,
                                        site_ref=SiteRefStructure(
                                            value='',
                                            version='001',
                                            ref='FR:78197:StopPlace:00004:LOC'
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        quay_type=QuayTypeEnumeration.BUS_STOP
                                    ),
                                    Quay(
                                        id='AURIGE:Quay:009:LOC',
                                        version='001',
                                        name=MultilingualString(
                                            content=[
                                                'Jules Michelet',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('2.070990'),
                                                latitude=Decimal('48.766409'),
                                                id='AURIGE:Location:00013:LOC'
                                            )
                                        ),
                                        image='https://www.google.fr/maps/@48.766619,2.071198,3a,18y,217.75h,86.27t/data=!3m6!1e1!3m4!1sXXWa9UouRxYsDj9LYGvkTw!2e0!7i13312!8i6656',
                                        road_address=RoadAddress(
                                            id='AURIGE:RoadAddress:address13:LOC',
                                            version='any',
                                            road_name=MultilingualString(
                                                content=[
                                                    'Rue Le Corbusier',
                                                ]
                                            )
                                        ),
                                        landmark=MultilingualString(
                                            content=[
                                                "Face à l'école maternelle Jeanne Moreau, coté impair (cotéopposé à l'école)",
                                            ]
                                        ),
                                        covered=CoveredEnumeration.COVERED,
                                        site_ref=SiteRefStructure(
                                            value='',
                                            version='001',
                                            ref='FR:78197:StopPlace:00004:LOC'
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
        ]
    ),
    version='1.01'
)
