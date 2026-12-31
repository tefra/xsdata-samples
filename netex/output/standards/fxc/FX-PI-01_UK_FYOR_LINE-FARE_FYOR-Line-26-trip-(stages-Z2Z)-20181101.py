from decimal import Decimal
from netex.models.access_right_in_product import AccessRightInProduct
from netex.models.access_rights_in_product_rel_structure import AccessRightsInProductRelStructure
from netex.models.administrative_zone_ref_structure import AdministrativeZoneRefStructure
from netex.models.all_modes_enumeration import AllModesEnumeration
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.alternative_name import AlternativeName
from netex.models.alternative_names_rel_structure import AlternativeNamesRelStructure
from netex.models.branding import Branding
from netex.models.branding_ref import BrandingRef
from netex.models.charging_moment import ChargingMoment
from netex.models.charging_moment_ref import ChargingMomentRef
from netex.models.class_of_use import ClassOfUse
from netex.models.class_ref_structure import ClassRefStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref import CodespaceRef
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.companion_profile import CompanionProfile
from netex.models.companion_profiles_rel_structure import CompanionProfilesRelStructure
from netex.models.condition_summary import ConditionSummary
from netex.models.contact_structure import ContactStructure
from netex.models.country_ref import CountryRef
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_role_type_enumeration import DataRoleTypeEnumeration
from netex.models.data_source import DataSource
from netex.models.data_source_ref_structure import DataSourceRefStructure
from netex.models.data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from netex.models.direction import Direction
from netex.models.directions_in_frame_rel_structure import DirectionsInFrameRelStructure
from netex.models.discount_basis_enumeration import DiscountBasisEnumeration
from netex.models.distance_matrix_element import DistanceMatrixElement
from netex.models.distance_matrix_element_price import DistanceMatrixElementPrice
from netex.models.distance_matrix_element_ref import DistanceMatrixElementRef
from netex.models.distance_matrix_elements_rel_structure import DistanceMatrixElementsRelStructure
from netex.models.distribution_assignment import DistributionAssignment
from netex.models.distribution_assignments_rel_structure import DistributionAssignmentsRelStructure
from netex.models.distribution_channel import DistributionChannel
from netex.models.distribution_channel_ref import DistributionChannelRef
from netex.models.distribution_channel_type_enumeration import DistributionChannelTypeEnumeration
from netex.models.distribution_channels_in_frame_rel_structure import DistributionChannelsInFrameRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.fare_frame import FareFrame
from netex.models.fare_frame_ref import FareFrameRef
from netex.models.fare_products_in_frame_rel_structure import FareProductsInFrameRelStructure
from netex.models.fare_structure_element import FareStructureElement
from netex.models.fare_structure_element_ref import FareStructureElementRef
from netex.models.fare_structure_element_refs_rel_structure import FareStructureElementRefsRelStructure
from netex.models.fare_structure_elements_rel_structure import FareStructureElementsRelStructure
from netex.models.fare_table_ref import FareTableRef
from netex.models.fare_tables_in_frame_rel_structure import FareTablesInFrameRelStructure
from netex.models.fare_zone import FareZone
from netex.models.fare_zones_in_frame_rel_structure import FareZonesInFrameRelStructure
from netex.models.frequency_of_use import FrequencyOfUse
from netex.models.frequency_of_use_type_enumeration import FrequencyOfUseTypeEnumeration
from netex.models.fulfilment_method import FulfilmentMethod
from netex.models.fulfilment_method_ref import FulfilmentMethodRef
from netex.models.fulfilment_method_type_enumeration import FulfilmentMethodTypeEnumeration
from netex.models.fulfilment_methods_in_frame_rel_structure import FulfilmentMethodsInFrameRelStructure
from netex.models.general_organisation import GeneralOrganisation
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignment
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignmentsRelStructure
from netex.models.geographical_unit import GeographicalUnit
from netex.models.geographical_units_rel_structure import GeographicalUnitsRelStructure
from netex.models.group_of_distance_matrix_elements import GroupOfDistanceMatrixElements
from netex.models.group_of_distance_matrix_elements_ref import GroupOfDistanceMatrixElementsRef
from netex.models.group_of_entities_in_frame_rel_structure import GroupOfEntitiesInFrameRelStructure
from netex.models.groups_of_distance_matrix_elements_rel_structure import GroupsOfDistanceMatrixElementsRelStructure
from netex.models.iana_country_tld_enumeration import IanaCountryTldEnumeration
from netex.models.info_link import InfoLink
from netex.models.info_links_rel_structure import InfoLinksRelStructure
from netex.models.interchanging import Interchanging
from netex.models.layer import Layer
from netex.models.layer_ref import LayerRef
from netex.models.line import Line
from netex.models.line_ref import LineRef
from netex.models.line_type_enumeration import LineTypeEnumeration
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.locale_structure import LocaleStructure
from netex.models.location_structure_2 import LocationStructure2
from netex.models.logical_operation_enumeration import LogicalOperationEnumeration
from netex.models.machine_readable_enumeration import MachineReadableEnumeration
from netex.models.media_type_enumeration import MediaTypeEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.network_filter_by_value_structure import NetworkFilterByValueStructure
from netex.models.network_frame_request_policy_structure import NetworkFrameRequestPolicyStructure
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.object_by_value_group_object_references import ObjectByValueGroupObjectReferences
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisation_group_validity_period import OrganisationGroupValidityPeriod
from netex.models.organisation_ref_structure import OrganisationRefStructure
from netex.models.organisation_type_enumeration import OrganisationTypeEnumeration
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.output_detail_enumeration import OutputDetailEnumeration
from netex.models.participant_ref import ParticipantRef
from netex.models.payment_method_enumeration import PaymentMethodEnumeration
from netex.models.point_of_interest_classification import PointOfInterestClassification
from netex.models.point_refs_rel_structure import PointRefsRelStructure
from netex.models.pos import Pos
from netex.models.preassigned_fare_product import PreassignedFareProduct
from netex.models.preassigned_fare_product_enumeration import PreassignedFareProductEnumeration
from netex.models.preassigned_fare_product_ref import PreassignedFareProductRef
from netex.models.price_unit import PriceUnit
from netex.models.price_units_rel_structure import PriceUnitsRelStructure
from netex.models.priceable_object_refs_rel_structure import PriceableObjectRefsRelStructure
from netex.models.priceable_object_version_structure import CellsRelStructure
from netex.models.priceable_object_version_structure import FareTable
from netex.models.priceable_object_version_structure import FareTablesRelStructure
from netex.models.pricing_parameter_set import PricingParameterSet
from netex.models.private_code import PrivateCode
from netex.models.private_codes import PrivateCodes
from netex.models.proof_of_identity_enumeration import ProofOfIdentityEnumeration
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.purpose_of_grouping import PurposeOfGrouping
from netex.models.resource_frame import ResourceFrame
from netex.models.resource_frame_ref import ResourceFrameRef
from netex.models.responsibility_role_assignment import ResponsibilityRoleAssignment
from netex.models.responsibility_role_assignments_rel_structure import ResponsibilityRoleAssignmentsRelStructure
from netex.models.responsibility_set import ResponsibilitySet
from netex.models.responsibility_set_ref_structure import ResponsibilitySetRefStructure
from netex.models.responsibility_sets_in_frame_rel_structure import ResponsibilitySetsInFrameRelStructure
from netex.models.round_trip import RoundTrip
from netex.models.round_trip_type_enumeration import RoundTripTypeEnumeration
from netex.models.sales_offer_package import SalesOfferPackage
from netex.models.sales_offer_package_element import SalesOfferPackageElement
from netex.models.sales_offer_package_elements_rel_structure import SalesOfferPackageElementsRelStructure
from netex.models.sales_offer_package_ref import SalesOfferPackageRef
from netex.models.sales_offer_packages_in_frame_rel_structure import SalesOfferPackagesInFrameRelStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.service_frame_ref import ServiceFrameRef
from netex.models.stakeholder_role_type_enumeration import StakeholderRoleTypeEnumeration
from netex.models.system_of_units import SystemOfUnits
from netex.models.tariff import Tariff
from netex.models.tariff_basis_enumeration import TariffBasisEnumeration
from netex.models.tariff_zone_ref_structure import TariffZoneRefStructure
from netex.models.tariffs_in_frame_rel_structure import TariffsInFrameRelStructure
from netex.models.topic_temporal_scope_group_selection_validity_conditions import TopicTemporalScopeGroupSelectionValidityConditions
from netex.models.transferability import Transferability
from netex.models.transport_organisation_group_address import TransportOrganisationGroupAddress
from netex.models.type_of_access_right_assignment import TypeOfAccessRightAssignment
from netex.models.type_of_access_right_assignment_ref import TypeOfAccessRightAssignmentRef
from netex.models.type_of_concession import TypeOfConcession
from netex.models.type_of_concession_ref import TypeOfConcessionRef
from netex.models.type_of_fare_contract_entry import TypeOfFareContractEntry
from netex.models.type_of_fare_product import TypeOfFareProduct
from netex.models.type_of_fare_product_ref import TypeOfFareProductRef
from netex.models.type_of_fare_structure_element import TypeOfFareStructureElement
from netex.models.type_of_fare_structure_element_ref import TypeOfFareStructureElementRef
from netex.models.type_of_frame_ref import TypeOfFrameRef
from netex.models.type_of_info_link_enumeration import TypeOfInfoLinkEnumeration
from netex.models.type_of_product_category import TypeOfProductCategory
from netex.models.type_of_projection import TypeOfProjection
from netex.models.type_of_sales_offer_package import TypeOfSalesOfferPackage
from netex.models.type_of_sales_offer_package_ref import TypeOfSalesOfferPackageRef
from netex.models.type_of_tariff import TypeOfTariff
from netex.models.type_of_tariff_ref import TypeOfTariffRef
from netex.models.type_of_travel_document import TypeOfTravelDocument
from netex.models.type_of_travel_document_ref import TypeOfTravelDocumentRef
from netex.models.type_of_travel_document_refs_rel_structure import TypeOfTravelDocumentRefsRelStructure
from netex.models.type_of_zone import TypeOfZone
from netex.models.types_of_frame_rel_structure import TypeOfFrame
from netex.models.types_of_travel_document_in_frame_rel_structure import TypesOfTravelDocumentInFrameRelStructure
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.usage_parameter_price import UsageParameterPrice
from netex.models.usage_parameter_prices_rel_structure import UsageParameterPricesRelStructure
from netex.models.usage_parameter_refs_rel_structure import UsageParameterRefsRelStructure
from netex.models.usage_parameters_in_frame_rel_structure import UsageParametersInFrameRelStructure
from netex.models.usage_parameters_rel_structure import UsageParametersRelStructure
from netex.models.user_profile import UserProfile
from netex.models.user_profile_ref import UserProfileRef
from netex.models.user_type_enumeration import UserTypeEnumeration
from netex.models.validable_element import ValidableElement
from netex.models.validable_element_ref import ValidableElementRef
from netex.models.validable_elements_rel_structure import ValidableElementsRelStructure
from netex.models.validity_parameter_assignments_rel_structure import ValidityParameterAssignmentsRelStructure
from netex.models.validity_parameters_rel_structure import ValidityParametersRelStructure
from netex.models.value_set import ValueSet
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.version_frame_refs_rel_structure import VersionFrameRefsRelStructure
from netex.models.zone_topology_enumeration import ZoneTopologyEnumeration
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2017, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2017, 12, 17, 9, 30, 46, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        ),
        description=MultilingualString(
            content=[
                'Request for First York Fares',
            ]
        ),
        topics=PublicationRequestStructure.Topics(
            network_frame_topic=[
                NetworkFrameTopicStructure(
                    choice=TopicTemporalScopeGroupSelectionValidityConditions(
                        validity_condition_dummy=[
                            AvailabilityCondition(
                                id='r1',
                                version='any',
                                from_date=XmlDateTime(2016, 2, 1, 0, 0, 0, 0, 0)
                            ),
                        ]
                    ),
                    choice_1=[
                        NetworkFilterByValueStructure(
                            layer_ref=LayerRef(
                                value='',
                                ref='fxc:fareNetwork_fareProducts_farePrices'
                            ),
                            object_references=ObjectByValueGroupObjectReferences(
                                choice=[
                                    LineRef(
                                        value='',
                                        version='1.0',
                                        ref='frst:NoE@York@26'
                                    ),
                                ]
                            )
                        ),
                    ]
                ),
            ]
        ),
        request_policy=NetworkFrameRequestPolicyStructure(
            request_detail=[
                OutputDetailEnumeration.ALL_WITH_XREF,
            ]
        )
    ),
    publication_refresh_interval=XmlDuration("P1M"),
    description=MultilingualString(
        content=[
            'Fares for York',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='epd:UK:FYOR_NoE:CompositeFrame_UK_PI_LINE_FARE_OFFER:Products@Trip@York@26:frst',
                validity_conditions_or_valid_between=[
                    ValidBetween(
                        from_date=XmlDateTime(2018, 11, 1, 0, 0, 0)
                    ),
                ],
                data_source_ref_attribute='frst:first_NoE',
                version='1.0',
                responsibility_set_ref_attribute='frst:tariffs',
                name=MultilingualString(
                    content=[
                        'First Group York Example ',
                    ]
                ),
                description=MultilingualString(
                    content=[
                        'This is an example showing how one might encode part a Zoneto zone  fare for route  First York toute 26 in NeTEx.',
                    ]
                ),
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    version='fxc:v1.0',
                    ref='fxc:UK:DFT:TypeOfFrame_UK_PI_LINE_FARE_OFFER:FXCP'
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='naptStop_data',
                            xmlns='naptStop',
                            xmlns_url='http://www.naptan.org.uk/stops',
                            description=MultilingualString(
                                content=[
                                    'UK National Public Transport Access Nodes: Stops.',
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
                            id='noc_data',
                            xmlns='noc',
                            xmlns_url='http://www.traveline.co.uk/noc',
                            description=MultilingualString(
                                content=[
                                    'UK national operator codes',
                                ]
                            )
                        ),
                        CodespaceRef(
                            value='',
                            ref='frst_data'
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='frst_data'
                    ),
                    default_currency='GBP'
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        FareFrame(
                            id='epd:UK:FYOR_NoE:FareFrame_UK_PI_FARE_NETWORK:Trip@York@26:frst',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'First York Zone to Zone Fares - Network',
                                ]
                            ),
                            description=MultilingualString(
                                content=[
                                    'This is an example showing how one might encode a sectioj n ("Distance") of the First York fare table',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                version='fxc:v1.0',
                                ref='fxc:UK:DFT:TypeOfFrame_UK_PI_FARE_NETWORK:FXCP'
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ServiceFrameRef(
                                        value='for stop points',
                                        version='1.0',
                                        ref='epd:UK:FYOR_NoE:ServiceFrame_UK_PI_NETWORK:York@26:frst'
                                    ),
                                ]
                            ),
                            fare_zones=FareZonesInFrameRelStructure(
                                fare_zone=[
                                    FareZone(
                                        id='frst:NoE@York@Piccadilly@1',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Piccadilly (1)',
                                            ]
                                        ),
                                        members=PointRefsRelStructure(
                                            choice=[
                                                ScheduledStopPointRef(
                                                    value='Piccadilly',
                                                    version='any',
                                                    ref='naptanStop:3290YYA01672'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='Dixon Lane',
                                                    version='any',
                                                    ref='naptanStop:3290YYA00217'
                                                ),
                                            ]
                                        ),
                                        zone_topology=ZoneTopologyEnumeration.SEQUENCE
                                    ),
                                    FareZone(
                                        id='frst:NoE@York@Fawcett_St@2',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Fawcett St (2)',
                                            ]
                                        ),
                                        members=PointRefsRelStructure(
                                            choice=[
                                                ScheduledStopPointRef(
                                                    value='The Barbican',
                                                    version='any',
                                                    ref='naptanStop:3290YYA00174'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='Howard Street',
                                                    version='any',
                                                    ref='naptanStop:3290YYA00180'
                                                ),
                                            ]
                                        ),
                                        zone_topology=ZoneTopologyEnumeration.SEQUENCE
                                    ),
                                    FareZone(
                                        id='frst:NoE@York@Alma_Terrace@3',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Alma Terrace (3)',
                                            ]
                                        ),
                                        members=PointRefsRelStructure(
                                            choice=[
                                                ScheduledStopPointRef(
                                                    value='Alma Terrace',
                                                    version='any',
                                                    ref='naptanStop:3290YYA00178'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='Imphal Barracks',
                                                    version='any',
                                                    ref='naptanStop:3290YYA00240'
                                                ),
                                            ]
                                        ),
                                        zone_topology=ZoneTopologyEnumeration.SEQUENCE
                                    ),
                                    FareZone(
                                        id='frst:NoE@York@Broadway@4',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Broadway (4)',
                                            ]
                                        ),
                                        members=PointRefsRelStructure(
                                            choice=[
                                                ScheduledStopPointRef(
                                                    value='Broadway Shops',
                                                    version='any',
                                                    ref='naptanStop:3290YYA00730'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='Smith Close',
                                                    version='any',
                                                    ref='naptanStop:3290YYA00731'
                                                ),
                                            ]
                                        ),
                                        zone_topology=ZoneTopologyEnumeration.SEQUENCE
                                    ),
                                    FareZone(
                                        id='frst:NoE@York@Fulford_Church@5',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Fulford Church (5)',
                                            ]
                                        ),
                                        members=PointRefsRelStructure(
                                            choice=[
                                                ScheduledStopPointRef(
                                                    value="Mitchel's Lane",
                                                    version='any',
                                                    ref='naptanStop:3290YYA00732'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='Stirling Grove',
                                                    version='any',
                                                    ref='naptanStop:3290YYA00733'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='Grants Avenue',
                                                    version='any',
                                                    ref='naptanStop:3290YYA01051'
                                                ),
                                                ScheduledStopPointRef(
                                                    value="St Oswald's Primary School",
                                                    version='any',
                                                    ref='naptanStop:3290YYA00734'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='Main Street',
                                                    version='any',
                                                    ref='naptanStop:3290YYA00253'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='Bay Horse',
                                                    version='any',
                                                    ref='naptanStop:3290YYA01680'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='Germany Beck',
                                                    version='any',
                                                    ref='naptanStop:3290YYA00256'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='Cemetery',
                                                    version='any',
                                                    ref='naptanStop:3290YYA01046'
                                                ),
                                            ]
                                        ),
                                        zone_topology=ZoneTopologyEnumeration.SEQUENCE
                                    ),
                                    FareZone(
                                        id='frst:NoE@York@Fordlands_Rd@6',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Fordlands Rd (6)',
                                            ]
                                        ),
                                        members=PointRefsRelStructure(
                                            choice=[
                                                ScheduledStopPointRef(
                                                    value='Fordlands Road',
                                                    version='any',
                                                    ref='naptanStop:3290YYA00259'
                                                ),
                                                ScheduledStopPointRef(
                                                    value='Fulford Crossfield Crescent',
                                                    version='any',
                                                    ref='naptanStop:3290YYA00258'
                                                ),
                                            ]
                                        ),
                                        zone_topology=ZoneTopologyEnumeration.SEQUENCE
                                    ),
                                ]
                            ),
                            distance_matrix_elements=DistanceMatrixElementsRelStructure(
                                distance_matrix_element_ref_or_distance_matrix_element=[
                                    DistanceMatrixElement(
                                        id='frst:York@26@1+2',
                                        version='1.0',
                                        choice=TariffZoneRefStructure(
                                            value='Piccadilly (1)',
                                            version='1.0',
                                            ref='frst:NoE@York@Piccadilly@1'
                                        ),
                                        choice_1=TariffZoneRefStructure(
                                            value='Fawcett St (2)',
                                            version='1.0',
                                            ref='frst:NoE@York@Fawcett_St@2'
                                        )
                                    ),
                                    DistanceMatrixElement(
                                        id='frst:York@26@1+3',
                                        version='1.0',
                                        choice=TariffZoneRefStructure(
                                            value='Piccadilly (1)',
                                            version='1.0',
                                            ref='frst:NoE@York@Piccadilly@1'
                                        ),
                                        choice_1=TariffZoneRefStructure(
                                            value='Alma Terrace (3)',
                                            version='1.0',
                                            ref='frst:NoE@York@Alma_Terrace@3'
                                        )
                                    ),
                                    DistanceMatrixElement(
                                        id='frst:York@26@1+4',
                                        version='1.0',
                                        choice=TariffZoneRefStructure(
                                            value='Piccadilly (1)',
                                            version='1.0',
                                            ref='frst:NoE@York@Piccadilly@1'
                                        ),
                                        choice_1=TariffZoneRefStructure(
                                            value='Broadway (4)',
                                            version='1.0',
                                            ref='frst:NoE@York@Broadway@4'
                                        )
                                    ),
                                    DistanceMatrixElement(
                                        id='frst:York@26@1+5',
                                        version='1.0',
                                        choice=TariffZoneRefStructure(
                                            value='Piccadilly (1)',
                                            version='1.0',
                                            ref='frst:NoE@York@Piccadilly@1'
                                        ),
                                        choice_1=TariffZoneRefStructure(
                                            value='Fulford Church (5)',
                                            version='1.0',
                                            ref='frst:NoE@York@Fulford_Church@5'
                                        )
                                    ),
                                    DistanceMatrixElement(
                                        id='frst:York@26@1+6',
                                        version='1.0',
                                        choice=TariffZoneRefStructure(
                                            value='Piccadilly (1)',
                                            version='1.0',
                                            ref='frst:NoE@York@Piccadilly@1'
                                        ),
                                        choice_1=TariffZoneRefStructure(
                                            value='Fordlands Rd (6)',
                                            version='1.0',
                                            ref='frst:NoE@York@Fordlands_Rd@6'
                                        )
                                    ),
                                    DistanceMatrixElement(
                                        id='frst:York@26@2+3',
                                        version='1.0',
                                        choice=TariffZoneRefStructure(
                                            value='Fawcett St (2)',
                                            version='1.0',
                                            ref='frst:NoE@York@Fawcett_St@2'
                                        ),
                                        choice_1=TariffZoneRefStructure(
                                            value='Alma Terrace (3)',
                                            version='1.0',
                                            ref='frst:NoE@York@Alma_Terrace@3'
                                        )
                                    ),
                                    DistanceMatrixElement(
                                        id='frst:York@26@2+4',
                                        version='1.0',
                                        choice=TariffZoneRefStructure(
                                            value='Fawcett St (2)',
                                            version='1.0',
                                            ref='frst:NoE@York@Fawcett_St@2'
                                        ),
                                        choice_1=TariffZoneRefStructure(
                                            value='Broadway (4)',
                                            version='1.0',
                                            ref='frst:NoE@York@Broadway@4'
                                        )
                                    ),
                                    DistanceMatrixElement(
                                        id='frst:York@26@2+5',
                                        version='1.0',
                                        choice=TariffZoneRefStructure(
                                            value='Fawcett St (2)',
                                            version='1.0',
                                            ref='frst:NoE@York@Fawcett_St@2'
                                        ),
                                        choice_1=TariffZoneRefStructure(
                                            value='Fulford Church (5)',
                                            version='1.0',
                                            ref='frst:NoE@York@Fulford_Church@5'
                                        )
                                    ),
                                    DistanceMatrixElement(
                                        id='frst:York@26@2+6',
                                        version='1.0',
                                        choice=TariffZoneRefStructure(
                                            value='Fawcett St (2)',
                                            version='1.0',
                                            ref='frst:NoE@York@Fawcett_St@2'
                                        ),
                                        choice_1=TariffZoneRefStructure(
                                            value='Fordlands Rd (6)',
                                            version='1.0',
                                            ref='frst:NoE@York@Fordlands_Rd@6'
                                        )
                                    ),
                                    DistanceMatrixElement(
                                        id='frst:York@26@3+4',
                                        version='1.0',
                                        choice=TariffZoneRefStructure(
                                            value='Alma Terrace (3)',
                                            version='1.0',
                                            ref='frst:NoE@York@Alma_Terrace@3'
                                        ),
                                        choice_1=TariffZoneRefStructure(
                                            value='Broadway (4)',
                                            version='1.0',
                                            ref='frst:NoE@York@Broadway@4'
                                        )
                                    ),
                                    DistanceMatrixElement(
                                        id='frst:York@26@3+5',
                                        version='1.0',
                                        choice=TariffZoneRefStructure(
                                            value='Alma Terrace (3)',
                                            version='1.0',
                                            ref='frst:NoE@York@Alma_Terrace@3'
                                        ),
                                        choice_1=TariffZoneRefStructure(
                                            value='Fulford Church (5)',
                                            version='1.0',
                                            ref='frst:NoE@York@Fulford_Church@5'
                                        )
                                    ),
                                    DistanceMatrixElement(
                                        id='frst:York@26@3+6',
                                        version='1.0',
                                        choice=TariffZoneRefStructure(
                                            value='Alma Terrace (3)',
                                            version='1.0',
                                            ref='frst:NoE@York@Alma_Terrace@3'
                                        ),
                                        choice_1=TariffZoneRefStructure(
                                            value='Fordlands Rd (6)',
                                            version='1.0',
                                            ref='frst:NoE@York@Fordlands_Rd@6'
                                        )
                                    ),
                                    DistanceMatrixElement(
                                        id='frst:York@26@4+5',
                                        version='1.0',
                                        choice=TariffZoneRefStructure(
                                            value='Broadway (4)',
                                            version='1.0',
                                            ref='frst:NoE@York@Broadway@4'
                                        ),
                                        choice_1=TariffZoneRefStructure(
                                            value='Fulford Church (5)',
                                            version='1.0',
                                            ref='frst:NoE@York@Fulford_Church@5'
                                        )
                                    ),
                                    DistanceMatrixElement(
                                        id='frst:York@26@4+6',
                                        version='1.0',
                                        choice=TariffZoneRefStructure(
                                            value='Broadway (4)',
                                            version='1.0',
                                            ref='frst:NoE@York@Broadway@4'
                                        ),
                                        choice_1=TariffZoneRefStructure(
                                            value='Fordlands Rd (6)',
                                            version='1.0',
                                            ref='frst:NoE@York@Fordlands_Rd@6'
                                        )
                                    ),
                                    DistanceMatrixElement(
                                        id='frst:York@26@5+6',
                                        version='1.0',
                                        choice=TariffZoneRefStructure(
                                            value='Fulford Church (5)',
                                            version='1.0',
                                            ref='frst:NoE@York@Fulford_Church@5'
                                        ),
                                        choice_1=TariffZoneRefStructure(
                                            value='Fordlands Rd (6)',
                                            version='1.0',
                                            ref='frst:NoE@York@Fordlands_Rd@6'
                                        )
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='epd:UK:FYOR_NoE:FareFrame_UK_PI_FARE_PRODUCT:Trip@York@26:frst',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'First York Zone to Zone Fares - products',
                                ]
                            ),
                            description=MultilingualString(
                                content=[
                                    'This is an example showing how one might encode the product part of the First York fare table in NeTEx.',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                version='fxc:v1.0',
                                ref='fxc:UK:DFT:TypeOfFrame_UK_PI_FARE_PRODUCT:FXCP'
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ResourceFrameRef(
                                        value='Uses Operator',
                                        version='1.0',
                                        ref='epd:UK:FYOR_NoE:ResourceFrame_UK_PI_COMMON:FYOR_NoE:frst'
                                    ),
                                    FareFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='epd:UK:FYOR_NoE:FareFrame_UK_PI_FARE_NETWORK:Trip@York@26:frst'
                                    ),
                                ]
                            ),
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='frst:Tariff@NoE_Z2Z@Trip',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    ValidBetween(
                                                        from_date=XmlDateTime(2016, 2, 1, 0, 0, 0, 0, 0),
                                                        to_date=XmlDateTime(2018, 10, 1, 0, 0, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'York Line 26  - Tariff',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'NoE tariff for unit section fare',
                                            ]
                                        ),
                                        document_links=InfoLinksRelStructure(
                                            info_link=[
                                                InfoLink(
                                                    value='https://www.firstgroup.com/york/tickets/ticket-prices',
                                                    type_of_info_link=[
                                                        TypeOfInfoLinkEnumeration.OTHER,
                                                    ]
                                                ),
                                            ]
                                        ),
                                        choice=OperatorRef(
                                            value='First York nocn:136365',
                                            version='1.0',
                                            ref='noc:FYOR'
                                        ),
                                        type_of_tariff_ref=TypeOfTariffRef(
                                            value='',
                                            version='fxc:v1.0',
                                            ref='fxc:zone_to_zone'
                                        ),
                                        tariff_basis=TariffBasisEnumeration.ZONE,
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='frst:Tariff@NoE_Z2Z@Trip@access_modes',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Available modes',
                                                        ]
                                                    ),
                                                    type_of_fare_structure_element_ref=TypeOfFareStructureElementRef(
                                                        value='',
                                                        version='fxc:v1.0',
                                                        ref='fxc:access'
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='frst:Tariff@NoE_Z2Z@Trip@access_modes',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            version='fxc:v1.0',
                                                            ref='fxc:can_access'
                                                        ),
                                                        validity_parameter_grouping_type=LogicalOperationEnumeration.OR,
                                                        validity_parameters=ValidityParametersRelStructure(
                                                            choice=[
                                                                ValidityParametersRelStructure.VehicleModes(
                                                                    value=[
                                                                        AllPublicTransportModesEnumeration.BUS,
                                                                    ]
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='frst:Tariff@NoE_Z2Z@Trip@access_lines',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Available lines',
                                                        ]
                                                    ),
                                                    type_of_fare_structure_element_ref=TypeOfFareStructureElementRef(
                                                        value='',
                                                        version='fxc:v1.0',
                                                        ref='fxc:access'
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='frst:Tariff@NoE_Z2Z@Trip@access_lines',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            version='fxc:v1.0',
                                                            ref='fxc:can_access'
                                                        ),
                                                        group_of_distance_matrix_elements_ref=GroupOfDistanceMatrixElementsRef(
                                                            value='',
                                                            version='1',
                                                            ref='frst:York@26'
                                                        ),
                                                        validity_parameter_grouping_type=LogicalOperationEnumeration.AND,
                                                        validity_parameters=ValidityParametersRelStructure(
                                                            choice=[
                                                                LineRef(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='frst:NoE@York@26'
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='frst:Tariff@NoE_Z2Z@Trip@eligibility',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'eligible user types',
                                                        ]
                                                    ),
                                                    type_of_fare_structure_element_ref=TypeOfFareStructureElementRef(
                                                        value='',
                                                        version='fxc:v1.0',
                                                        ref='fxc:eligibility'
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='frst:Tariff@NoE_Z2Z@eligibility',
                                                        version='1.0',
                                                        order=1,
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            version='fxc:v1.0',
                                                            ref='fxc:eligible'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.XOR,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                UserProfileRef(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='frst:adult'
                                                                ),
                                                                UserProfileRef(
                                                                    value='',
                                                                    version='1.0',
                                                                    ref='frst:young_person'
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                            ]
                                        ),
                                        groups_of_distance_matrix_elements=GroupsOfDistanceMatrixElementsRelStructure(
                                            group_of_distance_matrix_elements_ref_or_group_of_distance_matrix_elements=[
                                                GroupOfDistanceMatrixElements(
                                                    id='frst:York@26',
                                                    version='1',
                                                    members=DistanceMatrixElementsRelStructure(
                                                        distance_matrix_element_ref_or_distance_matrix_element=[
                                                            DistanceMatrixElementRef(
                                                                value='Piccadilly (1)  to  Fawcett St (2)',
                                                                version='1.0',
                                                                ref='frst:York@26@1+2'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='Piccadilly (1)  to  Alma Terrace (3)',
                                                                version='1.0',
                                                                ref='frst:York@26@1+3'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='Piccadilly (1)  to  Broadway (4)',
                                                                version='1.0',
                                                                ref='frst:York@26@1+4'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='Piccadilly (1)  to  Fulford Church (5)',
                                                                version='1.0',
                                                                ref='frst:York@26@1+5'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='Piccadilly (1)  to  Fordlands Rd (6)',
                                                                version='1.0',
                                                                ref='frst:York@26@1+6'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value=' Fawcett St (2)  to  Alma Terrace (3)',
                                                                version='1.0',
                                                                ref='frst:York@26@2+3'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='Fawcett St (2)  to  Broadway (4)',
                                                                version='1.0',
                                                                ref='frst:York@26@2+4'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='Fawcett St (2)  to  Fulford Church (5)',
                                                                version='1.0',
                                                                ref='frst:York@26@2+5'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='Fawcett St (2)  to  Fordlands Rd (6)',
                                                                version='1.0',
                                                                ref='frst:York@26@2+6'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='Alma Terrace (3)  to  Broadway (4)',
                                                                version='1.0',
                                                                ref='frst:York@26@3+4'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='Alma Terrace (3)  to  Fulford Church (5)',
                                                                version='1.0',
                                                                ref='frst:York@26@3+5'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='Alma Terrace (3)  to  Fordlands Rd (6)',
                                                                version='1.0',
                                                                ref='frst:York@26@3+6'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='Broadway (4)  to  Fulford Church (5)',
                                                                version='1.0',
                                                                ref='frst:York@26@4+5'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='Broadway (4)  to  Fordlands Rd (6)',
                                                                version='1.0',
                                                                ref='frst:York@26@4+6'
                                                            ),
                                                            DistanceMatrixElementRef(
                                                                value='Fulford Church (5)  to  Fordlands Rd (6)',
                                                                version='1.0',
                                                                ref='frst:York@26@5+6'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        fare_tables=FareTablesRelStructure(
                                            fare_table_ref_or_fare_table_dummy=[
                                                FareTableRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='frst:NoE_Z2Z@Trip@26'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_products=FareProductsInFrameRelStructure(
                                fare_product_dummy=[
                                    PreassignedFareProduct(
                                        id='frst:NoE_Z2Z@Trip',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'York Distance based (section fare) trip',
                                            ]
                                        ),
                                        charging_moment_ref=ChargingMomentRef(
                                            value='',
                                            version='fxc:v1.0',
                                            ref='fxc:prepayment'
                                        ),
                                        type_of_fare_product_ref_or_types_of_fare_product=TypeOfFareProductRef(
                                            value='',
                                            version='fxc:v1.0',
                                            ref='fxc:standard_product@trip@single'
                                        ),
                                        organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref=OperatorRef(
                                            value='First York nocn:136365',
                                            version='1.0',
                                            ref='noc:FYOR'
                                        ),
                                        condition_summary=ConditionSummary(
                                            tariff_basis=TariffBasisEnumeration.UNIT_SECTION,
                                            is_personal=True,
                                            is_refundable=True,
                                            has_discounted_fares=True
                                        ),
                                        validable_elements=ValidableElementsRelStructure(
                                            validable_element_ref_or_validable_element=[
                                                ValidableElement(
                                                    id='frst:NoE_Z2Z@Trip@travel',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Unlimited rides available for specifed periods',
                                                        ]
                                                    ),
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='frst:Tariff@NoE_Z2Z@Trip@access_modes'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='frst:Tariff@NoE_Z2Z@Trip@access_lines'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='frst:Tariff@NoE_Z2Z@Trip@eligibility'
                                                            ),
                                                        ]
                                                    ),
                                                    validity_parameter_assignments=ValidityParameterAssignmentsRelStructure(
                                                        access_right_parameter_assignment_dummy=[
                                                            GenericParameterAssignment(
                                                                id='frst:NoE_Z2Z@Trip@travel@conditions',
                                                                version='1.0',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Non transferable, single use',
                                                                    ]
                                                                ),
                                                                order=1,
                                                                type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                                    value='',
                                                                    version='fxc:v1.0',
                                                                    ref='fxc:condition_of_use'
                                                                ),
                                                                limitation_grouping_type=LogicalOperationEnumeration.AND,
                                                                limitations=UsageParametersRelStructure(
                                                                    choice=[
                                                                        Transferability(
                                                                            id='frst:NoE_Z2Z@Trip@travel@condition@transferability',
                                                                            version='1.0',
                                                                            can_transfer=False
                                                                        ),
                                                                        RoundTrip(
                                                                            id='frst:NoE_Z2Z@Trip@travel@condition@direction',
                                                                            version='1.0',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Single Trip',
                                                                                ]
                                                                            ),
                                                                            trip_type=RoundTripTypeEnumeration.SINGLE
                                                                        ),
                                                                        FrequencyOfUse(
                                                                            id='frst:NoE_Z2Z@Trip@travel@condition@frequency',
                                                                            version='1.0',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'One trip no transfers',
                                                                                ]
                                                                            ),
                                                                            frequency_of_use_type=FrequencyOfUseTypeEnumeration.SINGLE
                                                                        ),
                                                                        Interchanging(
                                                                            id='frst:NoE_Z2Z@Trip@travel@condition@interchange',
                                                                            version='1.0',
                                                                            can_interchange=False
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='frst:NoE_Z2Z@Trip',
                                                    version='1.0',
                                                    order=1,
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='frst:NoE_Z2Z@Trip@travel'
                                                    )
                                                ),
                                            ]
                                        ),
                                        product_type=PreassignedFareProductEnumeration.SINGLE_TRIP
                                    ),
                                ]
                            ),
                            sales_offer_packages=SalesOfferPackagesInFrameRelStructure(
                                sales_offer_package=[
                                    SalesOfferPackage(
                                        id='frst:NoE_Z2Z@Trip-SOP@p-ticket',
                                        version='1.0',
                                        branding_ref=BrandingRef(
                                            value='',
                                            version='1.0',
                                            ref='frst:FYOR@brand'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'First York Trip Fare - p-ticket',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Single trip on section fare',
                                            ]
                                        ),
                                        type_of_sales_offer_package_ref=TypeOfSalesOfferPackageRef(
                                            value='',
                                            version='fxc:v1.0',
                                            ref='fxc:standard_product@operator'
                                        ),
                                        condition_summary=ConditionSummary(
                                            is_personal=False,
                                            can_break_journey=False
                                        ),
                                        distribution_assignments=DistributionAssignmentsRelStructure(
                                            distribution_assignment_ref_or_distribution_assignment=[
                                                DistributionAssignment(
                                                    id='frst:NoE_Z2Z@Trip-SOP@p-ticket',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Onboard',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'Pay for ticket onboard',
                                                        ]
                                                    ),
                                                    order=1,
                                                    all_distribution_channels_ref_or_group_of_distribution_channels_ref_or_distribution_channel_ref=DistributionChannelRef(
                                                        value='',
                                                        version='fxc:v1.0',
                                                        ref='fxc:on_board'
                                                    ),
                                                    payment_methods=[
                                                        PaymentMethodEnumeration.CONTACTLESS_PAYMENT_CARD,
                                                        PaymentMethodEnumeration.CONTACTLESS_TRAVEL_CARD,
                                                        PaymentMethodEnumeration.CASH,
                                                        PaymentMethodEnumeration.CREDIT_CARD,
                                                        PaymentMethodEnumeration.DEBIT_CARD,
                                                    ],
                                                    fulfilment_method_ref=FulfilmentMethodRef(
                                                        value='',
                                                        version='fxc:v1.0',
                                                        ref='fxc:collect_on_board'
                                                    )
                                                ),
                                            ]
                                        ),
                                        sales_offer_package_elements=SalesOfferPackageElementsRelStructure(
                                            sales_offer_package_element_ref_or_sales_offer_package_element=[
                                                SalesOfferPackageElement(
                                                    id='frst:NoE_Z2Z@Trip-SOP@p-ticket',
                                                    version='1.0',
                                                    type_of_travel_document_ref=TypeOfTravelDocumentRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='frst:paper-ticket'
                                                    ),
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=PreassignedFareProductRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='frst:NoE_Z2Z@Trip'
                                                    ),
                                                    order=1
                                                ),
                                            ]
                                        )
                                    ),
                                    SalesOfferPackage(
                                        id='frst:NoE_Z2Z@Trip-SOP@m-ticket',
                                        version='1.0',
                                        branding_ref=BrandingRef(
                                            value='',
                                            version='1.0',
                                            ref='frst:FYOR@brand'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'First York - m-ticket',
                                            ]
                                        ),
                                        condition_summary=ConditionSummary(
                                            is_personal=True,
                                            can_break_journey=False
                                        ),
                                        distribution_assignments=DistributionAssignmentsRelStructure(
                                            distribution_assignment_ref_or_distribution_assignment=[
                                                DistributionAssignment(
                                                    id='frst:NoE_Z2Z@Trip-SOP@m-ticket@mobile_app',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Mobile app',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'Pay for ticket online with mobile app',
                                                        ]
                                                    ),
                                                    order=1,
                                                    all_distribution_channels_ref_or_group_of_distribution_channels_ref_or_distribution_channel_ref=DistributionChannelRef(
                                                        value='',
                                                        version='fxc:v1.0',
                                                        ref='fxc:online'
                                                    ),
                                                    payment_methods=[
                                                        PaymentMethodEnumeration.MOBILE_PHONE,
                                                        PaymentMethodEnumeration.CREDIT_CARD,
                                                        PaymentMethodEnumeration.DEBIT_CARD,
                                                    ],
                                                    fulfilment_method_ref=FulfilmentMethodRef(
                                                        value='',
                                                        version='fxc:v1.0',
                                                        ref='fxc:mobile_app'
                                                    )
                                                ),
                                            ]
                                        ),
                                        sales_offer_package_elements=SalesOfferPackageElementsRelStructure(
                                            sales_offer_package_element_ref_or_sales_offer_package_element=[
                                                SalesOfferPackageElement(
                                                    id='frst:NoE_Z2Z@Trip-SOP@m-ticket',
                                                    version='1.0',
                                                    type_of_travel_document_ref=TypeOfTravelDocumentRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='frst:m-ticket'
                                                    ),
                                                    preassigned_fare_product_ref_or_fare_product_ref_or_sale_discount_right_ref=PreassignedFareProductRef(
                                                        value='',
                                                        version='1.0',
                                                        ref='frst:NoE_Z2Z@Trip'
                                                    ),
                                                    validity_parameter_assignments=GenericParameterAssignmentsRelStructure(
                                                        generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                            GenericParameterAssignment(
                                                                id='frst:NoE_Z2Z@Trip-SOP@m-ticket@conditions@Transferability ',
                                                                version='1.0',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Transferable, to child',
                                                                    ]
                                                                ),
                                                                order=1,
                                                                type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                                    value='',
                                                                    version='fxc:v1.0',
                                                                    ref='fxc:condition_of_use'
                                                                ),
                                                                limitations=UsageParametersRelStructure(
                                                                    choice=[
                                                                        Transferability(
                                                                            id='frst:NoE_Z2Z@Trip-SOP@m-ticket@conditions@Transferability',
                                                                            version='1.0',
                                                                            name=MultilingualString(
                                                                                content=[
                                                                                    'Child tickets',
                                                                                ]
                                                                            ),
                                                                            description=MultilingualString(
                                                                                content=[
                                                                                    'Customers can send tickets to a child or young person by using the sharing feature on child and young person tickets. As it stands, this function is only available for child tickets - adult tickets cannot be shared. The instructions below tell you all you need to know about sharing a ticket once it has been purchased:',
                                                                                ]
                                                                            ),
                                                                            can_transfer=True,
                                                                            maximum_number_of_named_transferees=1
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    order=1
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='epd:UK:FYOR_NoE:FareFrame_UK_PI_FARE_PRICE:Trip@York@26:frst',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'First York section ("Distance Based") Trip Fare - Prices',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                version='fxc:v1.0',
                                ref='fxc:UK:DFT:TypeOfFrame_UK_PI_FARE_PRICE:FXCP'
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    FareFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='epd:UK:FYOR_NoE:FareFrame_UK_PI_FARE_PRODUCT:Trip@York@26:frst'
                                    ),
                                ]
                            ),
                            fare_tables=FareTablesInFrameRelStructure(
                                fare_table_dummy=[
                                    FareTable(
                                        id='frst:NoE_Z2Z@Trip@26',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'First York Z2Z Trip Fare for Line 26',
                                            ]
                                        ),
                                        prices_for=PriceableObjectRefsRelStructure(
                                            choice=[
                                                PreassignedFareProductRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='frst:NoE_Z2Z@Trip'
                                                ),
                                                SalesOfferPackageRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='frst:NoE_Z2Z@Trip-SOP@p-ticket'
                                                ),
                                                SalesOfferPackageRef(
                                                    value='',
                                                    version='1.0',
                                                    ref='frst:NoE_Z2Z@Trip-SOP@m-ticket'
                                                ),
                                            ]
                                        ),
                                        organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref=OperatorRef(
                                            value='First York nocn:136365',
                                            version='1.0',
                                            ref='noc:FYOR'
                                        ),
                                        includes=FareTablesRelStructure(
                                            fare_table_ref_or_fare_table_dummy=[
                                                FareTable(
                                                    id='frst:NoE_Z2Z@Trip@York@26@Adult',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Adult Line 26 prices',
                                                        ]
                                                    ),
                                                    limitations=UsageParameterRefsRelStructure(
                                                        choice=[
                                                            UserProfileRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='frst:adult'
                                                            ),
                                                        ]
                                                    ),
                                                    cells=CellsRelStructure(
                                                        choice=[
                                                            DistanceMatrixElementPrice(
                                                                id='frst:York26@1+2@adult',
                                                                version='1.0',
                                                                amount=Decimal(100),
                                                                distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                    value='Piccadilly (1) to Fawcett St (2)',
                                                                    version='1.0',
                                                                    ref='frst:York@26@1+2'
                                                                )
                                                            ),
                                                            DistanceMatrixElementPrice(
                                                                id='frst:York26@1+3@adult',
                                                                version='1.0',
                                                                amount=Decimal(100),
                                                                distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                    value='Piccadilly (1) to Alma Terrace (3)',
                                                                    version='1.0',
                                                                    ref='frst:York@26@1+3'
                                                                )
                                                            ),
                                                            DistanceMatrixElementPrice(
                                                                id='frst:York26@1+4@adult',
                                                                version='1.0',
                                                                amount=Decimal(180),
                                                                distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                    value='Piccadilly (1) to Broadway (4)',
                                                                    version='1.0',
                                                                    ref='frst:York@26@1+4'
                                                                )
                                                            ),
                                                            DistanceMatrixElementPrice(
                                                                id='frst:York26@1+5@adult',
                                                                version='1.0',
                                                                amount=Decimal(180),
                                                                distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                    value='Piccadilly (1) to Fulford Church (5)',
                                                                    version='1.0',
                                                                    ref='frst:York@26@1+5'
                                                                )
                                                            ),
                                                            DistanceMatrixElementPrice(
                                                                id='frst:York26@1+6@adult',
                                                                version='1.0',
                                                                amount=Decimal(180),
                                                                distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                    value='Piccadilly (1) to Fordlands Rd (6)',
                                                                    version='1.0',
                                                                    ref='frst:York@26@1+6'
                                                                )
                                                            ),
                                                            DistanceMatrixElementPrice(
                                                                id='frst:York26@2+3@adult',
                                                                version='1.0',
                                                                amount=Decimal(100),
                                                                distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                    value='Fawcett St (2) to Alma Terrace (3)',
                                                                    version='1.0',
                                                                    ref='frst:York@26@2+3'
                                                                )
                                                            ),
                                                            DistanceMatrixElementPrice(
                                                                id='frst:York26@2+4@adult',
                                                                version='1.0',
                                                                amount=Decimal(100),
                                                                distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                    value='Fawcett St (2) to Broadway (4)',
                                                                    version='1.0',
                                                                    ref='frst:York@26@2+4'
                                                                )
                                                            ),
                                                            DistanceMatrixElementPrice(
                                                                id='frst:York26@2+5@adult',
                                                                version='1.0',
                                                                amount=Decimal(100),
                                                                distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                    value='Fawcett St (2) to Fulford Church (5)',
                                                                    version='1.0',
                                                                    ref='frst:York@26@2+5'
                                                                )
                                                            ),
                                                            DistanceMatrixElementPrice(
                                                                id='frst:York26@2+6@adult',
                                                                version='1.0',
                                                                amount=Decimal(180),
                                                                distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                    value='Fawcett St (2) to Fordlands Rd (6)',
                                                                    version='1.0',
                                                                    ref='frst:York@26@2+6'
                                                                )
                                                            ),
                                                            DistanceMatrixElementPrice(
                                                                id='frst:York26@3+4@adult',
                                                                version='1.0',
                                                                amount=Decimal(100),
                                                                distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                    value='Alma Terrace (3) to Broadway (4)',
                                                                    version='1.0',
                                                                    ref='frst:York@26@3+4'
                                                                )
                                                            ),
                                                            DistanceMatrixElementPrice(
                                                                id='frst:York26@3+5@adult',
                                                                version='1.0',
                                                                amount=Decimal(100),
                                                                distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                    value='Alma Terrace (3) to Fulford Church (5)',
                                                                    version='1.0',
                                                                    ref='frst:York@26@3+5'
                                                                )
                                                            ),
                                                            DistanceMatrixElementPrice(
                                                                id='frst:York26@3+6@adult',
                                                                version='1.0',
                                                                amount=Decimal(100),
                                                                distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                    value='Alma Terrace (3) to Fordlands Rd (6)',
                                                                    version='1.0',
                                                                    ref='frst:York@26@3+6'
                                                                )
                                                            ),
                                                            DistanceMatrixElementPrice(
                                                                id='frst:York26@4+5@adult',
                                                                version='1.0',
                                                                amount=Decimal(100),
                                                                distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                    value='Broadway (4) to Fulford Church (5)',
                                                                    version='1.0',
                                                                    ref='frst:York@26@4+5'
                                                                )
                                                            ),
                                                            DistanceMatrixElementPrice(
                                                                id='frst:York26@4+6@adult',
                                                                version='1.0',
                                                                amount=Decimal(100),
                                                                distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                    value='Broadway (4) to Fordlands Rd (6)',
                                                                    version='1.0',
                                                                    ref='frst:York@26@4+6'
                                                                )
                                                            ),
                                                            DistanceMatrixElementPrice(
                                                                id='frst:York26@5+6@adult',
                                                                version='1.0',
                                                                amount=Decimal(100),
                                                                distance_matrix_element_ref_or_group_of_distance_matrix_elements_ref=DistanceMatrixElementRef(
                                                                    value='Fulford Church (5) to Fordlands Rd (6)',
                                                                    version='1.0',
                                                                    ref='frst:York@26@5+6'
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
                        ),
                        ServiceFrame(
                            id='epd:UK:FYOR_NoE:ServiceFrame_UK_PI_NETWORK:York@26:frst',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'First - Network Elements for BYork line 2',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                version='fxc:v1.0',
                                ref='fxc:UK:DFT:TypeOfFrame_UK_PI_NETWORK:FXCP'
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ResourceFrameRef(
                                        value='Uses Operator',
                                        version='1.0',
                                        ref='epd:UK:FYOR_NoE:ResourceFrame_UK_PI_COMMON:FYOR_NoE:frst'
                                    ),
                                ]
                            ),
                            directions=DirectionsInFrameRelStructure(
                                direction=[
                                    Direction(
                                        id='frst:NoE@York@from_centre',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'From CIty Centre',
                                            ]
                                        )
                                    ),
                                    Direction(
                                        id='frst:NoE@York@towards_centre',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Towards CIty Centre',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            lines=LinesInFrameRelStructure(
                                line_dummy=[
                                    Line(
                                        id='frst:NoE@York@26',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Line 26',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                '(York - Fulford)',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='26'
                                        ),
                                        operator_ref=OperatorRef(
                                            value='First York nocn:136365',
                                            version='1.0',
                                            ref='noc:FYOR'
                                        ),
                                        line_type=LineTypeEnumeration.LOCAL
                                    ),
                                ]
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA01672',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Piccadilly',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    460516.0,
                                                    451696.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA00217',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Dixon Lane',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    460681.0,
                                                    451432.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA00174',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'The Barbican',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    460785.0,
                                                    451203.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA00180',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Howard Street',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    460862.0,
                                                    450755.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA00178',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Alma Terrace',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    460884.0,
                                                    450536.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA00240',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Imphal Barracks',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    460883.0,
                                                    450110.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA00251',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Anson Drive',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    460944.0,
                                                    449814.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA00730',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Broadway Shops',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    461194.0,
                                                    449849.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA00731',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Smith Close',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    461588.0,
                                                    449812.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA00732',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                "Mitchel's Lane",
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    461776.0,
                                                    449827.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA00733',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Stirling Grove',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    461640.0,
                                                    449635.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA01051',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Grants Avenue',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    461366.0,
                                                    449505.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA00734',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                "St Oswald's Primary School",
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    461138.0,
                                                    449476.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA00253',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Main Street',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    461031.0,
                                                    449250.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA01680',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Bay Horse',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    461091.0,
                                                    449018.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA00256',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Germany Beck',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    461193.0,
                                                    448772.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA01046',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Cemetery',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    461267.0,
                                                    448653.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA00259',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Fordlands Road',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    461363.0,
                                                    448560.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='naptanStop:3290YYA00258',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Fulford Crossfield Crescent',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            pos=Pos(
                                                value=[
                                                    461458.0,
                                                    448466.0,
                                                ]
                                            ),
                                            srs_name='UKOS'
                                        )
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='epd:UK:FYOR_NoE:FareFrame_UK_PI_FARE_COMMON:FYOR_NoE:frst',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'First York common parameters',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                version='fxc:v1.0',
                                ref='fxc:UK:DFT:TypeOfFrame_UK_PI_FARE_COMMON:FXCP'
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    FareFrameRef(
                                        value='for types of concession',
                                        version='fxc:v1.0',
                                        ref='fxc:UK:DFT:FareFrame_UK_PI_METADATA:FareXChange:fxc'
                                    ),
                                ]
                            ),
                            usage_parameters=UsageParametersInFrameRelStructure(
                                usage_parameter_dummy=[
                                    UserProfile(
                                        id='frst:adult',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Adult',
                                            ]
                                        ),
                                        type_of_concession_ref=TypeOfConcessionRef(
                                            value='',
                                            version='fxc:v1.0',
                                            ref='fxc:none'
                                        ),
                                        discount_basis=DiscountBasisEnumeration.NONE
                                    ),
                                    UserProfile(
                                        id='frst:young_person',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Young person',
                                            ]
                                        ),
                                        type_of_concession_ref=TypeOfConcessionRef(
                                            value='',
                                            version='fxc:v1.0',
                                            ref='fxc:child'
                                        ),
                                        minimum_age=5,
                                        maximum_age=16,
                                        discount_basis=DiscountBasisEnumeration.DISCOUNT
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='epd:UK:FYOR_NoE:ResourceFrame_UK_PI_COMMON:FYOR_NoE:frst',
                            data_source_ref_attribute='frst:first_NoE',
                            version='1.0',
                            responsibility_set_ref_attribute='frst:network_data',
                            name=MultilingualString(
                                content=[
                                    'Operator specific common resources',
                                ]
                            ),
                            type_of_frame_ref=TypeOfFrameRef(
                                value='',
                                version='fxc:v1.0',
                                ref='fxc:UK:DFT:TypeOfFrame_UK_PI_COMMON:FXCP'
                            ),
                            codespaces=CodespacesRelStructure(
                                codespace_ref_or_codespace=[
                                    Codespace(
                                        id='frst_data',
                                        xmlns='mb',
                                        xmlns_url='http://www.firstgroup.com/',
                                        description=MultilingualString(
                                            content=[
                                                'Firstgroup data',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            data_sources=DataSourcesInFrameRelStructure(
                                data_source=[
                                    DataSource(
                                        id='frst:first_NoE',
                                        version='1.0',
                                        email='feedback@firstgroup.com'
                                    ),
                                    DataSource(
                                        id='fxc:common',
                                        version='fxc:v1.0'
                                    ),
                                ]
                            ),
                            responsibility_sets=ResponsibilitySetsInFrameRelStructure(
                                responsibility_set=[
                                    ResponsibilitySet(
                                        id='frst:tariffs',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Tariffs',
                                            ]
                                        ),
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='frst:tariff_data@creates',
                                                    version='1.0',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.CREATES,
                                                    ],
                                                    stakeholder_role_type=[
                                                        StakeholderRoleTypeEnumeration.FARE_MANAGEMENT,
                                                    ],
                                                    responsible_organisation_ref=OrganisationRefStructure(
                                                        value='',
                                                        version='1.0',
                                                        ref='noc:FYOR'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ResponsibilitySet(
                                        id='frst:network_data',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Network data',
                                            ]
                                        ),
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='frst:network_data@creates',
                                                    version='1.0',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.CREATES,
                                                    ],
                                                    stakeholder_role_type=[
                                                        StakeholderRoleTypeEnumeration.PLANNING,
                                                    ],
                                                    responsible_organisation_ref=OrganisationRefStructure(
                                                        value='',
                                                        version='1.0',
                                                        ref='noc:FYOR'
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
                                        id='frst:Branding',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Operator Branding',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                Branding(
                                                    id='frst:FYOR@brand',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'First',
                                                        ]
                                                    ),
                                                    url='https://www.firstgroup.com/sites/all/themes/custom/fg2015/assets/img/branding/first-bus-logo.svg'
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.BRANDING
                                    ),
                                    ValueSet(
                                        name_of_class_attribute=NameOfClass.TYPE_OF_TRAVEL_DOCUMENT,
                                        id='frst:TypeOfTravelDocument',
                                        version='1.0',
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfTravelDocument(
                                                    id='frst:paper-ticket',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Bought on the bus with Cash',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'Paper ticket',
                                                        ]
                                                    ),
                                                    url='https://www.firstgroup.com/buy-ticket/contactless-payments',
                                                    is_smart_card=False,
                                                    media_type=MediaTypeEnumeration.PAPER_TICKET
                                                ),
                                                TypeOfTravelDocument(
                                                    id='frst:m-ticket',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Stored on your mobile phone as m-tickets',
                                                        ]
                                                    ),
                                                    url='https://www.firstgroup.com/buy-ticket/mtickets-faqs',
                                                    is_smart_card=False,
                                                    media_type=MediaTypeEnumeration.MOBILE_APP
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Operator(
                                        id='noc:FYOR',
                                        version='1.0',
                                        private_codes=PrivateCodes(
                                            private_code=[
                                                PrivateCode(
                                                    value='nocn:136365',
                                                    type_value='nocn'
                                                ),
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='FYOR'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'First York Limited',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'First',
                                            ]
                                        ),
                                        trading_name=MultilingualString(
                                            content=[
                                                'First York',
                                            ]
                                        ),
                                        contact_details=ContactStructure(
                                            phone='0345 646 0707'
                                        ),
                                        organisation_type=[
                                            OrganisationTypeEnumeration.OPERATOR,
                                        ],
                                        address=TransportOrganisationGroupAddress(
                                            building_name=MultilingualString(
                                                content=[
                                                    ' Princes Exchange ',
                                                ]
                                            ),
                                            street=MultilingualString(
                                                content=[
                                                    '2 Princes Square',
                                                ]
                                            ),
                                            town=MultilingualString(
                                                content=[
                                                    'Leeds',
                                                ]
                                            ),
                                            post_code='LS1 4HY'
                                        ),
                                        primary_mode=AllModesEnumeration.BUS
                                    ),
                                ]
                            )
                        ),
                    ]
                )
            ),
            CompositeFrame(
                id='fxc:UK:DFT:TypeOfFrame_UK_PI_METADATA_OFFER:FXCP',
                validity_conditions_or_valid_between=[
                    ValidBetween(
                        from_date=XmlDateTime(2015, 2, 1, 0, 0, 0),
                        to_date=XmlDateTime(2020, 12, 31, 12, 0, 0)
                    ),
                ],
                data_source_ref_attribute='fxc:common',
                version='fxc:v1.0',
                responsibility_set_ref_attribute='fxc:FXC_metadata',
                name=MultilingualString(
                    content=[
                        'UK Bus Profile common resources',
                    ]
                ),
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    version='fxc:v1.0',
                    ref='fxc:UK:DFT:TypeOfFrame_UK_PI_METADATA_OFFER:FXCP'
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='fxc_metadata'
                    ),
                    default_data_source_ref=DataSourceRefStructure(
                        value='',
                        version='fxc:v1.0',
                        ref='fxc:dft'
                    ),
                    default_responsibility_set_ref=ResponsibilitySetRefStructure(
                        value='',
                        version='fxc:v1.0',
                        ref='fxc:FXC_metadata'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='fxc:UK:DFT:ResourceFrame_UK_PI_METADATA_FRAMES:FXCP:fxc',
                            data_source_ref_attribute='fxc:dft',
                            version='fxc:v1.0',
                            responsibility_set_ref_attribute='fxc:FXC_metadata',
                            name=MultilingualString(
                                content=[
                                    'UK FXCP  Fare profile Frame types and codepaces',
                                ]
                            ),
                            codespaces=CodespacesRelStructure(
                                codespace_ref_or_codespace=[
                                    Codespace(
                                        id='fxc_metadata',
                                        xmlns='fxc',
                                        xmlns_url='netex.org.uk/fxc',
                                        description=MultilingualString(
                                            content=[
                                                'UK FareXChange Profile metadata',
                                            ]
                                        )
                                    ),
                                    Codespace(
                                        id='epd_data',
                                        xmlns='epd',
                                        xmlns_url='http://fnetex-cen.eu/epd',
                                        description=MultilingualString(
                                            content=[
                                                'European Passenger Information profile data -use for UK frame names',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            data_sources=DataSourcesInFrameRelStructure(
                                data_source=[
                                    DataSource(
                                        id='fxc:dft',
                                        version='fxc:v1.0',
                                        email='standards@netex.org.uk'
                                    ),
                                ]
                            ),
                            responsibility_sets=ResponsibilitySetsInFrameRelStructure(
                                responsibility_set=[
                                    ResponsibilitySet(
                                        id='fxc:FXC_metadata',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Common',
                                            ]
                                        ),
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='fxc:FXC_metadata:DfT',
                                                    version='fxc:v1.0',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.CREATES,
                                                        DataRoleTypeEnumeration.DISTRIBUTES,
                                                    ],
                                                    stakeholder_role_type=[
                                                        StakeholderRoleTypeEnumeration.DATA_REGISTRAR,
                                                    ],
                                                    responsible_organisation_ref=OrganisationRefStructure(
                                                        value='',
                                                        ref='nptg:DfT',
                                                        version_ref='nptg:v2.1'
                                                    ),
                                                    responsible_area_ref=AdministrativeZoneRefStructure(
                                                        value='',
                                                        ref='nptgUkRegion:GB',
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
                                        id='fxc:Types_of_Specific_Frame_Basic',
                                        version='fxc:1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of FXC Specific  Frame Basic ',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_COMMON:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK FXCP  common Local resources',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.RESOURCE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_CALENDAR:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK FXCP  Service calendar',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.SERVICE_CALENDAR_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_STOP:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK FXCP Stops: NapTAN Stop Place  and NPTG Locations Frame',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.SITE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_NETWORK:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK FXCP Network',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.SERVICE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_TIMETABLE:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK FXCP Tietable: N',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.TIMETABLE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_METADATA:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK Bus Profile common resources',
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
                                        id='fxc:Types_of_Offer_Frame_Basic',
                                        version='fxc::v2.4',
                                        name=MultilingualString(
                                            content=[
                                                'Types of UK Offer Frame',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_STOP_OFFER:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK FXCP   composite container STOP OFFER',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.COMPOSITE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_LINE_OFFER:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK FXCP   composite container LINE OFFER',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.COMPOSITE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_NETWORK_OFFER:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK FXCP   composite container LINE OFFER',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.COMPOSITE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_METADATA_OFFER:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK FXCP composite used to group other UKmetadta',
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
                                        id='fxc:Types_of_Specific_Frame_for_Fares',
                                        version='fxc:1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of FXC Specific  Frame',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_FARE_COMMON:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK Bus Profile fare common paramaters',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.FARE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_FARE_NETWORK:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK Bus Profile fare network',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.SERVICE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_FARE_PRODUCT:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK FXCP Fare Porducts Frame',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.FARE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_FARE_PRICE:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK FXCP Fare Prices Frame',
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
                                        id='fxc:Types_of_Offer_Frame_for_Fares',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of UK Offer Frame',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_STOP_FARE_OFFER:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK FXCP   composite container STOP OFFER',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.COMPOSITE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_LINE_FARE_OFFER:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK FXCP   composite container LINE OFFER',
                                                        ]
                                                    ),
                                                    frame_class_ref=ClassRefStructure(
                                                        value='',
                                                        name_of_class=NameOfClass.COMPOSITE_FRAME
                                                    )
                                                ),
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_NETWORK_FARE_OFFER:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK FXCP   composite container NETWORK OFFER',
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
                                        id='fxc:Types_of_Transaction_Frame',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of UK Trasnaction  Frame',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFrame(
                                                    id='fxc:UK:DFT:TypeOfFrame_UK_PI_FARE_TRANSACTIONS:FXCP',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'UK Bus Profile Operator sample transactions',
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
                        FareFrame(
                            id='fxc:UK:DFT:FareFrame_UK_PI_METADATA:FareXChange:fxc',
                            data_source_ref_attribute='fxc:dft',
                            version='fxc:v1.0',
                            responsibility_set_ref_attribute='fxc:FXC_metadata',
                            name=MultilingualString(
                                content=[
                                    'FXCP Values for Farexchange',
                                ]
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_codespace_ref=CodespaceRefStructure(
                                    value='',
                                    ref='fxc_metadata'
                                ),
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    version='fxc:v1.0',
                                    ref='fxc:dft'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    version='fxc:v1.0',
                                    ref='fxc:FXC_metadata'
                                )
                            ),
                            pricing_parameter_set=PricingParameterSet(
                                id='fxc:Common_Resources',
                                version='fxc:v1.0',
                                price_units=PriceUnitsRelStructure(
                                    price_unit_ref_or_price_unit=[
                                        PriceUnit(
                                            id='fxc:GBP',
                                            version='fxc:v1.0',
                                            private_codes=PrivateCodes(
                                                private_code=[
                                                    PrivateCode(
                                                        value='£'
                                                    ),
                                                ]
                                            ),
                                            name=MultilingualString(
                                                content=[
                                                    'Pound Sterling',
                                                ]
                                            ),
                                            precision=2
                                        ),
                                        PriceUnit(
                                            id='fxc:EUR',
                                            version='fxc:v1.0',
                                            private_codes=PrivateCodes(
                                                private_code=[
                                                    PrivateCode(
                                                        value='€'
                                                    ),
                                                ]
                                            ),
                                            name=MultilingualString(
                                                content=[
                                                    'Euro',
                                                ]
                                            ),
                                            precision=2
                                        ),
                                    ]
                                )
                            ),
                            geographical_units=GeographicalUnitsRelStructure(
                                geographical_unit_ref_or_geographical_unit=[
                                    GeographicalUnit(
                                        id='fxc:mi',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Distance Unit Miles',
                                            ]
                                        )
                                    ),
                                    GeographicalUnit(
                                        id='fxc:km',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Distance Unit Kilometres',
                                            ]
                                        )
                                    ),
                                    GeographicalUnit(
                                        id='fxc:unit_stage',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Distance Unit Stage',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            usage_parameters=UsageParametersInFrameRelStructure(
                                usage_parameter_dummy=[
                                    UserProfile(
                                        id='fxc:adult',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Adult',
                                            ]
                                        ),
                                        type_of_concession_ref=TypeOfConcessionRef(
                                            value='',
                                            version='fxc:v1.0',
                                            ref='fxc:none'
                                        ),
                                        user_type=UserTypeEnumeration.ADULT,
                                        discount_basis=DiscountBasisEnumeration.NONE,
                                        companion_profiles=CompanionProfilesRelStructure(
                                            companion_profile_ref_or_companion_profile=[
                                                CompanionProfile(
                                                    id='fxc:adult@infant',
                                                    version='fxc:v1.0',
                                                    user_profile_ref=UserProfileRef(
                                                        value='',
                                                        version='fxc:v1.0',
                                                        ref='fxc:infant'
                                                    ),
                                                    minimum_number_of_persons=0,
                                                    maximum_number_of_persons=3
                                                ),
                                            ]
                                        )
                                    ),
                                    UserProfile(
                                        id='fxc:child',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Child',
                                            ]
                                        ),
                                        type_of_concession_ref=TypeOfConcessionRef(
                                            value='',
                                            version='fxc:v1.0',
                                            ref='fxc:child'
                                        ),
                                        user_type=UserTypeEnumeration.CHILD,
                                        minimum_age=5,
                                        maximum_age=15
                                    ),
                                    UserProfile(
                                        id='fxc:infant',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Infant',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Up to three children under 5 years of age, accompanied by a fare paying adult or child passenger, and not occupying a seat, may travel free of charge on the Company’s services.',
                                            ]
                                        ),
                                        prices=UsageParameterPricesRelStructure(
                                            usage_parameter_price_ref_or_usage_parameter_price_or_cell_ref=[
                                                UsageParameterPrice(
                                                    id='fxc:infant',
                                                    version='fxc:v1.0',
                                                    amount=Decimal(0)
                                                ),
                                            ]
                                        ),
                                        type_of_concession_ref=TypeOfConcessionRef(
                                            value='',
                                            version='fxc:v1.0',
                                            ref='fxc:infant'
                                        ),
                                        user_type=UserTypeEnumeration.INFANT,
                                        minimum_age=0,
                                        maximum_age=4,
                                        discount_basis=DiscountBasisEnumeration.FREE,
                                        companion_profiles=CompanionProfilesRelStructure(
                                            companion_profile_ref_or_companion_profile=[
                                                CompanionProfile(
                                                    id='fxc:infant@adult',
                                                    version='fxc:v1.0',
                                                    user_profile_ref=UserProfileRef(
                                                        value='',
                                                        version='fxc:v1.0',
                                                        ref='fxc:adult'
                                                    ),
                                                    minimum_number_of_persons=1,
                                                    maximum_number_of_persons=1,
                                                    discount_basis=DiscountBasisEnumeration.NONE
                                                ),
                                            ]
                                        )
                                    ),
                                    UserProfile(
                                        id='fxc:student',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Student',
                                            ]
                                        ),
                                        type_of_concession_ref=TypeOfConcessionRef(
                                            value='',
                                            version='fxc:v1.0',
                                            ref='fxc:student'
                                        ),
                                        user_type=UserTypeEnumeration.STUDENT,
                                        proof_required=[
                                            ProofOfIdentityEnumeration.MEMBERSHIP_CARD,
                                        ],
                                        discount_basis=DiscountBasisEnumeration.DISCOUNT
                                    ),
                                    UserProfile(
                                        id='fxc:senior',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Senior',
                                            ]
                                        ),
                                        type_of_concession_ref=TypeOfConcessionRef(
                                            value='',
                                            version='fxc:v1.0',
                                            ref='fxc:child'
                                        ),
                                        user_type=UserTypeEnumeration.SENIOR,
                                        minimum_age=60
                                    ),
                                ]
                            ),
                            distribution_channels=DistributionChannelsInFrameRelStructure(
                                distribution_channel=[
                                    DistributionChannel(
                                        id='fxc:online',
                                        version='fxc:v1.0',
                                        short_name=MultilingualString(
                                            content=[
                                                'Internet sales',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    id='fxc:online_de',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Internetverkauf',
                                                        ]
                                                    ),
                                                    order=1
                                                ),
                                                AlternativeName(
                                                    id='fxc:online_fr',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            "A vendre par l'internet",
                                                        ]
                                                    ),
                                                    order=1
                                                ),
                                            ]
                                        ),
                                        distribution_channel_type=DistributionChannelTypeEnumeration.ONLINE,
                                        is_obligatory=False
                                    ),
                                    DistributionChannel(
                                        id='fxc:online_subscription',
                                        version='fxc:v1.0',
                                        short_name=MultilingualString(
                                            content=[
                                                'online autonatic subscription to renew',
                                            ]
                                        ),
                                        distribution_channel_type=DistributionChannelTypeEnumeration.ONLINE,
                                        is_obligatory=False
                                    ),
                                    DistributionChannel(
                                        id='fxc:at_stop',
                                        version='fxc:v1.0',
                                        short_name=MultilingualString(
                                            content=[
                                                'In station sale by machine, counter or payg',
                                            ]
                                        ),
                                        distribution_channel_type=DistributionChannelTypeEnumeration.AT_STOP,
                                        is_obligatory=False
                                    ),
                                    DistributionChannel(
                                        id='fxc:self_service_ticket_machine',
                                        version='fxc:v1.0',
                                        short_name=MultilingualString(
                                            content=[
                                                'Automatic Ticket Machine',
                                            ]
                                        ),
                                        distribution_channel_type=DistributionChannelTypeEnumeration.AT_STOP
                                    ),
                                    DistributionChannel(
                                        id='fxc:pay_as_you_go_device',
                                        version='fxc:v1.0',
                                        short_name=MultilingualString(
                                            content=[
                                                'Pay as you go device - eg smartcard',
                                            ]
                                        ),
                                        distribution_channel_type=DistributionChannelTypeEnumeration.AT_STOP
                                    ),
                                    DistributionChannel(
                                        id='fxc:at_counter',
                                        version='fxc:v1.0',
                                        short_name=MultilingualString(
                                            content=[
                                                'Ticket counter sale',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    id='fxc:at_counter_de',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Schalter',
                                                        ]
                                                    ),
                                                    order=1
                                                ),
                                                AlternativeName(
                                                    id='fxc:at_counter_fr',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'A vendre par le guichet',
                                                        ]
                                                    ),
                                                    order=1
                                                ),
                                            ]
                                        ),
                                        distribution_channel_type=DistributionChannelTypeEnumeration.AT_STOP,
                                        is_obligatory=False
                                    ),
                                    DistributionChannel(
                                        id='fxc:on_board',
                                        version='fxc:v1.0',
                                        short_name=MultilingualString(
                                            content=[
                                                'on_board',
                                            ]
                                        ),
                                        distribution_channel_type=DistributionChannelTypeEnumeration.ON_BOARD,
                                        is_obligatory=False
                                    ),
                                    DistributionChannel(
                                        id='fxc:call_centre',
                                        version='fxc:v1.0',
                                        short_name=MultilingualString(
                                            content=[
                                                'Call Centre',
                                            ]
                                        ),
                                        distribution_channel_type=DistributionChannelTypeEnumeration.TELEPHONE,
                                        is_obligatory=False
                                    ),
                                    DistributionChannel(
                                        id='fxc:operator_travel_shop',
                                        version='fxc:v1.0',
                                        short_name=MultilingualString(
                                            content=[
                                                'Operator Travel Shop',
                                            ]
                                        ),
                                        distribution_channel_type=DistributionChannelTypeEnumeration.TELEPHONE,
                                        is_obligatory=False
                                    ),
                                    DistributionChannel(
                                        id='fxc:travel_agent',
                                        version='fxc:v1.0',
                                        short_name=MultilingualString(
                                            content=[
                                                'Travel Agent',
                                            ]
                                        ),
                                        distribution_channel_type=DistributionChannelTypeEnumeration.AGENCY,
                                        is_obligatory=False
                                    ),
                                    DistributionChannel(
                                        id='fxc:employee_organisation',
                                        version='fxc:v1.0',
                                        short_name=MultilingualString(
                                            content=[
                                                'Employee Organisation',
                                            ]
                                        ),
                                        distribution_channel_type=DistributionChannelTypeEnumeration.OTHER,
                                        is_obligatory=False
                                    ),
                                    DistributionChannel(
                                        id='fxc:statutory_organisation',
                                        version='fxc:v1.0',
                                        short_name=MultilingualString(
                                            content=[
                                                'Statutory Organisation',
                                            ]
                                        ),
                                        distribution_channel_type=DistributionChannelTypeEnumeration.OTHER,
                                        is_obligatory=False
                                    ),
                                ]
                            ),
                            fulfilment_methods=FulfilmentMethodsInFrameRelStructure(
                                fulfilment_method=[
                                    FulfilmentMethod(
                                        id='fxc:collect_on_board',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Collect on board',
                                            ]
                                        ),
                                        fulfilment_method_type=FulfilmentMethodTypeEnumeration.CONDUCTOR,
                                        types_of_travel_document=TypeOfTravelDocumentRefsRelStructure(
                                            type_of_travel_document_ref=[
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:printed_ticket'
                                                ),
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:hand_written_ticket'
                                                ),
                                            ]
                                        )
                                    ),
                                    FulfilmentMethod(
                                        id='fxc:collect_from_machine',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Collect from machine',
                                            ]
                                        ),
                                        fulfilment_method_type=FulfilmentMethodTypeEnumeration.TICKET_MACHINE,
                                        requires_booking_reference=True,
                                        types_of_travel_document=TypeOfTravelDocumentRefsRelStructure(
                                            type_of_travel_document_ref=[
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:printed_ticket'
                                                ),
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:magstripe_printed_ticket'
                                                ),
                                            ]
                                        )
                                    ),
                                    FulfilmentMethod(
                                        id='fxc:collect_at_counter',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Collect at counter',
                                            ]
                                        ),
                                        fulfilment_method_type=FulfilmentMethodTypeEnumeration.TICKET_OFFICE,
                                        types_of_travel_document=TypeOfTravelDocumentRefsRelStructure(
                                            type_of_travel_document_ref=[
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:printed_ticket'
                                                ),
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:magstripe_printed_ticket'
                                                ),
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:pass'
                                                ),
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:smart_card'
                                                ),
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:hand_written_ticket'
                                                ),
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:smart_card'
                                                ),
                                            ]
                                        )
                                    ),
                                    FulfilmentMethod(
                                        id='fxc:collect_from_agent',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Travel agent issues ticket directly',
                                            ]
                                        ),
                                        fulfilment_method_type=FulfilmentMethodTypeEnumeration.AGENT,
                                        types_of_travel_document=TypeOfTravelDocumentRefsRelStructure(
                                            type_of_travel_document_ref=[
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:printed_ticket'
                                                ),
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:electronic_document'
                                                ),
                                            ]
                                        )
                                    ),
                                    FulfilmentMethod(
                                        id='fxc:mobile_app',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Mobile App',
                                            ]
                                        ),
                                        fulfilment_method_type=FulfilmentMethodTypeEnumeration.MOBILE_APP,
                                        types_of_travel_document=TypeOfTravelDocumentRefsRelStructure(
                                            type_of_travel_document_ref=[
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:mobile_app_ticket'
                                                ),
                                            ]
                                        )
                                    ),
                                    FulfilmentMethod(
                                        id='fxc:self_print',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Self Print',
                                            ]
                                        ),
                                        fulfilment_method_type=FulfilmentMethodTypeEnumeration.SELFPRINT,
                                        types_of_travel_document=TypeOfTravelDocumentRefsRelStructure(
                                            type_of_travel_document_ref=[
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:self_print_ticket'
                                                ),
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:electronic_document'
                                                ),
                                            ]
                                        )
                                    ),
                                    FulfilmentMethod(
                                        id='fxc:online_propagation',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Online propagation',
                                            ]
                                        ),
                                        fulfilment_method_type=FulfilmentMethodTypeEnumeration.VALIDATOR,
                                        types_of_travel_document=TypeOfTravelDocumentRefsRelStructure(
                                            type_of_travel_document_ref=[
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:mobile_app_ticket'
                                                ),
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:smart_card'
                                                ),
                                            ]
                                        )
                                    ),
                                    FulfilmentMethod(
                                        id='fxc:email',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'EMAIL',
                                            ]
                                        ),
                                        fulfilment_method_type=FulfilmentMethodTypeEnumeration.EMAIL,
                                        types_of_travel_document=TypeOfTravelDocumentRefsRelStructure(
                                            type_of_travel_document_ref=[
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:self_print_ticket'
                                                ),
                                            ]
                                        )
                                    ),
                                    FulfilmentMethod(
                                        id='fxc:post',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Send ticket by post',
                                            ]
                                        ),
                                        fulfilment_method_type=FulfilmentMethodTypeEnumeration.POST,
                                        types_of_travel_document=TypeOfTravelDocumentRefsRelStructure(
                                            type_of_travel_document_ref=[
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:printed_ticket'
                                                ),
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:magstripe_printed_ticket'
                                                ),
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:pass'
                                                ),
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:smart_card'
                                                ),
                                            ]
                                        )
                                    ),
                                    FulfilmentMethod(
                                        id='fxc:courier',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Send ticket by courier',
                                            ]
                                        ),
                                        fulfilment_method_type=FulfilmentMethodTypeEnumeration.OTHER,
                                        types_of_travel_document=TypeOfTravelDocumentRefsRelStructure(
                                            type_of_travel_document_ref=[
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:printed_ticket'
                                                ),
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:magstripe_printed_ticket'
                                                ),
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:pass'
                                                ),
                                                TypeOfTravelDocumentRef(
                                                    value='',
                                                    version='fxc:v1.0',
                                                    ref='fxc:smart_card'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            types_of_travel_documents=TypesOfTravelDocumentInFrameRelStructure(
                                type_of_travel_document=[
                                    TypeOfTravelDocument(
                                        id='fxc:distribution_channel_dependent',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Depends on channel used',
                                            ]
                                        ),
                                        media_type=MediaTypeEnumeration.OTHER
                                    ),
                                    TypeOfTravelDocument(
                                        id='fxc:printed_ticket',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Printed Ticket',
                                            ]
                                        ),
                                        media_type=MediaTypeEnumeration.PAPER_TICKET,
                                        machine_readable=[
                                            MachineReadableEnumeration.OCR,
                                        ]
                                    ),
                                    TypeOfTravelDocument(
                                        id='fxc:hand_written_ticket',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Hand written ticket',
                                            ]
                                        ),
                                        media_type=MediaTypeEnumeration.PAPER_TICKET
                                    ),
                                    TypeOfTravelDocument(
                                        id='fxc:magstripe_printed_ticket',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Printed Ticket with magnetic Stripe',
                                            ]
                                        ),
                                        media_type=MediaTypeEnumeration.PAPER_TICKET,
                                        machine_readable=[
                                            MachineReadableEnumeration.MAGNETIC_STRIP,
                                        ]
                                    ),
                                    TypeOfTravelDocument(
                                        id='fxc:self_print_ticket',
                                        version='fxc:v1.0',
                                        media_type=MediaTypeEnumeration.SELF_PRINT_PAPER_TICKET,
                                        machine_readable=[
                                            MachineReadableEnumeration.OCR,
                                        ]
                                    ),
                                    TypeOfTravelDocument(
                                        id='fxc:pass',
                                        version='fxc:v1.0',
                                        media_type=MediaTypeEnumeration.CARD,
                                        machine_readable=[
                                            MachineReadableEnumeration.BAR_CODE,
                                        ]
                                    ),
                                    TypeOfTravelDocument(
                                        id='fxc:mobile_app_ticket',
                                        version='fxc:v1.0',
                                        media_type=MediaTypeEnumeration.MOBILE_APP,
                                        machine_readable=[
                                            MachineReadableEnumeration.OCR,
                                        ]
                                    ),
                                    TypeOfTravelDocument(
                                        id='fxc:smart_card',
                                        version='fxc:v1.0',
                                        media_type=MediaTypeEnumeration.CARD,
                                        machine_readable=[
                                            MachineReadableEnumeration.CHIP,
                                        ]
                                    ),
                                    TypeOfTravelDocument(
                                        id='fxc:electronic_document',
                                        version='fxc:v1.0',
                                        media_type=MediaTypeEnumeration.NONE,
                                        machine_readable=[
                                            MachineReadableEnumeration.OCR,
                                        ]
                                    ),
                                    TypeOfTravelDocument(
                                        id='fxc:membership_card',
                                        version='fxc:v1.0',
                                        media_type=MediaTypeEnumeration.CARD,
                                        machine_readable=[
                                            MachineReadableEnumeration.NONE,
                                        ]
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='fxc:UK:DFT:ResourceFrame_UK_PI_METADATA:FareXChange:fxc',
                            data_source_ref_attribute='fxc:dft',
                            version='fxc:v1.0',
                            responsibility_set_ref_attribute='fxc:FXC_metadata',
                            name=MultilingualString(
                                content=[
                                    'FXCP - Fare profile  metadata',
                                ]
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_codespace_ref=CodespaceRefStructure(
                                    value='',
                                    ref='fxc_metadata'
                                ),
                                default_data_source_ref=DataSourceRefStructure(
                                    value='',
                                    version='fxc:v1.0',
                                    ref='fxc:dft'
                                ),
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    version='fxc:v1.0',
                                    ref='fxc:FXC_metadata'
                                ),
                                default_locale=LocaleStructure(
                                    time_zone_offset=Decimal(0),
                                    time_zone='GMT',
                                    summer_time_zone_offset=Decimal(1),
                                    summer_time_zone='BST',
                                    default_language='en'
                                ),
                                default_location_system='WGS84',
                                default_system_of_units=SystemOfUnits.SI_KILOMETRES_AND_METRES,
                                default_currency='GBP'
                            ),
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    ValueSet(
                                        id='fxc:PointsOfInterest_Classifications',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of POI',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                PointOfInterestClassification(
                                                    id='fxc:operator_travel_shop',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Travel Shop',
                                                        ]
                                                    )
                                                ),
                                                PointOfInterestClassification(
                                                    id='fxc:tourist_information_centre',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Tourist Information Centre',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.POINT_OF_INTEREST_CLASSIFICATION
                                    ),
                                    ValueSet(
                                        id='fxc:Types_of_FareZone',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of FARE ZONE',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfZone(
                                                    id='fxc:fare_zone@operator',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Operator defined zone',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='fxc:fare_zone@multi_operator',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'MultiOperator defined zone',
                                                        ]
                                                    )
                                                ),
                                                TypeOfZone(
                                                    id='fxc:fare_zone@concessionary',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Concessionary scheme zone',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_ZONE
                                    ),
                                    ValueSet(
                                        id='fxc:Types_of_ProductCategory',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of PRODUCT CATEGORY',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfProductCategory(
                                                    id='fxc:urban_bus',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Urban Bus',
                                                        ]
                                                    )
                                                ),
                                                TypeOfProductCategory(
                                                    id='fxc:rural_bus',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Rural Bus',
                                                        ]
                                                    )
                                                ),
                                                TypeOfProductCategory(
                                                    id='fxc:park_and_ride',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Rural Bus',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_PRODUCT_CATEGORY
                                    ),
                                    ValueSet(
                                        id='fxc:PurposesOfGrouping',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Purposes of Grouping',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                PurposeOfGrouping(
                                                    id='fxc:route_exclusion',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Routes to be ommitted',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.PURPOSE_OF_GROUPING
                                    ),
                                    ValueSet(
                                        id='fxc:ChargingMoments',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of CHARGING MOMENT',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                ChargingMoment(
                                                    id='fxc:prepayment',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Prepaid',
                                                        ]
                                                    )
                                                ),
                                                ChargingMoment(
                                                    id='fxc:prepayment@pay_as_you_go',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Prepaid - pay as you go',
                                                        ]
                                                    )
                                                ),
                                                ChargingMoment(
                                                    id='fxc:prepayment@bundled',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Prepaid - paid along with a base product',
                                                        ]
                                                    )
                                                ),
                                                ChargingMoment(
                                                    id='fxc:prepayment@free',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Prepaid - free issue',
                                                        ]
                                                    )
                                                ),
                                                ChargingMoment(
                                                    id='fxc::post_payment',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Postpaid',
                                                        ]
                                                    )
                                                ),
                                                ChargingMoment(
                                                    id='fxc::post_payment_periodic',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Postpaid',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.CHARGING_MOMENT
                                    ),
                                    ValueSet(
                                        id='fxc:Types_of_FareProduct@trip',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of FARE PRODUCT - Trip',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFareProduct(
                                                    id='fxc:standard_product@trip@short_hop',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Short hop fare',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareProduct(
                                                    id='fxc:standard_product@trip@single',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Single fare',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareProduct(
                                                    id='fxc:era:standard_product@trip@time_limited',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Time Limited fare',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareProduct(
                                                    id='fxc:special_product@trip@period_return',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Period return fare',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareProduct(
                                                    id='fxc:era:special_produc@trip@day_return',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Day retirn fare',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FARE_PRODUCT
                                    ),
                                    ValueSet(
                                        id='fxc:Types_of_FareProduct@pass',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of FARE PRODUCT - Pass',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFareProduct(
                                                    id='fxc:standard_product@pass@day',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'day pass - till end of fare day',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareProduct(
                                                    id='fxc:standard_product@pass@24H',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            '24H from time of activation',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareProduct(
                                                    id='fxc:standard_product@pass@period',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Pass for a specifed period',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FARE_PRODUCT
                                    ),
                                    ValueSet(
                                        id='fxc:Types_of_FareProduct@carnet',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types Of FARE PRODUC- Pass',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFareProduct(
                                                    id='fxc:standard_product@carnet@trips',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Carnet of trips.',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareProduct(
                                                    id='fxc:standard_product@carnet@days',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            "Carnet of 1 day' passes.",
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FARE_PRODUCT
                                    ),
                                    ValueSet(
                                        id='fxc:Types_of_FareProduct@discount',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types Of FARE PRODUCT - Pass',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFareProduct(
                                                    id='fxc:standard_product@discount@sales',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Sales discount righty',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareProduct(
                                                    id='fxc:standard_product@discount@usage',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Usage discount rights',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FARE_PRODUCT
                                    ),
                                    ValueSet(
                                        id='fxc:Types_of_FareProduct@stored_value',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of FARE PRODUCT - Epurse',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFareProduct(
                                                    id='fxc:standard_product@stored_value@epurse',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Epurse',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FARE_PRODUCT
                                    ),
                                    ValueSet(
                                        id='fxc:Types_of_SalesOfferPackage',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of SALES OFFER PACKAGE.',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfSalesOfferPackage(
                                                    id='fxc:standard_product@all_operators',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Product is standard and supported by all operators',
                                                        ]
                                                    )
                                                ),
                                                TypeOfSalesOfferPackage(
                                                    id='fxc:standard_product@multi_operator',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Product is standrad and supported by all operators',
                                                        ]
                                                    )
                                                ),
                                                TypeOfSalesOfferPackage(
                                                    id='fxc:standard_product@operator',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Single operator standard product',
                                                        ]
                                                    )
                                                ),
                                                TypeOfSalesOfferPackage(
                                                    id='fxc:special_product@operator',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Single operator special product',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_SALES_OFFER_PACKAGE
                                    ),
                                    ValueSet(
                                        id='fxc:Classes_of_Use',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of CLASS OF USE.',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                ClassOfUse(
                                                    id='fxc:first',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'First Class',
                                                        ]
                                                    )
                                                ),
                                                ClassOfUse(
                                                    id='fxc:second',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Second Class',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.CLASS_OF_USE
                                    ),
                                    ValueSet(
                                        id='fxc:Types_of_Projection',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of PROJECTION',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfProjection(
                                                    id='fxc:tariff_zone_border',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'The boundary stops for a fare_zone',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_PROJECTION
                                    ),
                                    ValueSet(
                                        id='fxc:Types_of_FareContractEntry',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of FARE CONTRACT ENTRY',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFareContractEntry(
                                                    id='fxc:product_purchase',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Purchase',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareContractEntry(
                                                    id='fxc:product_refund',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Refund',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareContractEntry(
                                                    id='fxc:online_purchase',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Online Purchase',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareContractEntry(
                                                    id='fxc:on_board_purchase',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Cash Purchase',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FARE_CONTRACT_ENTRY
                                    ),
                                    ValueSet(
                                        id='fxc:Types_of_Concession',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of CONCESSION',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfConcession(
                                                    id='fxc:none',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Adult',
                                                        ]
                                                    )
                                                ),
                                                TypeOfConcession(
                                                    id='fxc:infant',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Infant',
                                                        ]
                                                    )
                                                ),
                                                TypeOfConcession(
                                                    id='fxc:child',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Child',
                                                        ]
                                                    )
                                                ),
                                                TypeOfConcession(
                                                    id='fxc:youth',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Youth',
                                                        ]
                                                    )
                                                ),
                                                TypeOfConcession(
                                                    id='fxc:school_pupil',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'School pupil',
                                                        ]
                                                    )
                                                ),
                                                TypeOfConcession(
                                                    id='fxc:student',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Student',
                                                        ]
                                                    )
                                                ),
                                                TypeOfConcession(
                                                    id='fxc:young_adult',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Youth',
                                                        ]
                                                    )
                                                ),
                                                TypeOfConcession(
                                                    id='fxc:senior',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Senior',
                                                        ]
                                                    )
                                                ),
                                                TypeOfConcession(
                                                    id='fxc:registered_disabled',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Registered disabled',
                                                        ]
                                                    )
                                                ),
                                                TypeOfConcession(
                                                    id='fxc:animal',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Animal',
                                                        ]
                                                    )
                                                ),
                                                TypeOfConcession(
                                                    id='fxc:social',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Social',
                                                        ]
                                                    )
                                                ),
                                                TypeOfConcession(
                                                    id='fxc:statutory',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Statutory',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_CONCESSION
                                    ),
                                    ValueSet(
                                        id='fxc:Types_of_Tariff',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Spatial Types of Tariff',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfTariff(
                                                    id='fxc:Distance_kilometers',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Kilometer Distance Kilometers',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='fxc:flat',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Flat',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='fxc:point_to_point',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Point to point',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='fxc:zone_to_zone',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Zone to Zone',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='fxc:zonal',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Zonal',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='fxc:section',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Section',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='fxc:banded',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Section',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='fxc:stored_value',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Stored value',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='fxc:discount',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Discount value',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='fxc:multitrip',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Multitrip carnet',
                                                        ]
                                                    )
                                                ),
                                                TypeOfTariff(
                                                    id='fxc:identity_card',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'SIdentity',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_TARIFF
                                    ),
                                    ValueSet(
                                        id='fxc:Types_of_FareStructureElement',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'FXCP: Types of FARE STRUCTURE ELEMENT.',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFareStructureElement(
                                                    id='fxc:access',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Access rights',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareStructureElement(
                                                    id='fxc:access_when',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Fare demand :peak /off peak etc access rights to use or travel during some period',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareStructureElement(
                                                    id='fxc:accepted_by',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Accepted by operator',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareStructureElement(
                                                    id='fxc:eligibility',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Eligibility to purchase',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareStructureElement(
                                                    id='fxc:groups',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Group tickets available',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareStructureElement(
                                                    id='fxc:durations',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Time intervals',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareStructureElement(
                                                    id='fxc:intervals',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Time intervals',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareStructureElement(
                                                    id='fxc:prerequisites',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Defines required entitlements',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareStructureElement(
                                                    id='fxc:entitles',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Gives right to other products',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareStructureElement(
                                                    id='fxc:sale_conditions',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Defines a condition or restriction on purchase',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareStructureElement(
                                                    id='fxc:travel_conditions',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Condition on use',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareStructureElement(
                                                    id='fxc:validity',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Validity',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareStructureElement(
                                                    id='fxc:carnet_units',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Specifies units for purchase',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareStructureElement(
                                                    id='fxc:outlets',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Specifies where a purchase can be made',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareStructureElement(
                                                    id='fxc:quotas',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Quotas',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareStructureElement(
                                                    id='fxc:steps',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Steps in sequence',
                                                        ]
                                                    )
                                                ),
                                                TypeOfFareStructureElement(
                                                    id='fxc:payment_schedules',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Payment Schedules',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_FARE_STRUCTURE_ELEMENT
                                    ),
                                    ValueSet(
                                        id='fxc:Types_of_AccessRightAssignment',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Types of Access Right Assignment',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:eligible',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Eligible for a product or discount',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:can_access',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Grants access rights to use or travel on',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:cannot_access',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Revokes access rights to use or travel on',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:must_access',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Requires access rights to use or travel on',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:can_access_when',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Grants access rights to use or travel during some period',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:can_access_if_purchased',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Right defines a property that may be Accessed if purchased',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:can_use_with_type_of_travel_document',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Right defines tyoe travel document condition',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:condition_of_use',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Defines a condition or restriction on use',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:condition_of_sale',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Defines a condition or restriction on purchase',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:can_purchase',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Gives right to purchase',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:can_purchase_when',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Specifies when a purchase can be made',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:can_purchase_where',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Specifies where a purchase can be made',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:gives_entitlement',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Gives right to other products',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:prerequisites',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Requires right to other products',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:penalties',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Penalties for misuuse',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:can_use_to_pay_for',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Gives ability to purchase automatically using',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:payment_schedules',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Specifices if subscription or single payment',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:reservation_condition',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Indicates need for reservation',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:distribution_channel_restriction',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Constrains availability for distribution by a channel',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:use_before',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Takes properties from group package',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:quota_applies',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Quota applies',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:promotion_applies',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Promotion applies',
                                                        ]
                                                    )
                                                ),
                                                TypeOfAccessRightAssignment(
                                                    id='fxc:validity_chaining',
                                                    version='fxc:v1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Quota applies',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.TYPE_OF_ACCESS_RIGHT_ASSIGNMENT
                                    ),
                                ]
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    GeneralOrganisation(
                                        id='fxc:DfT',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Department for Transport',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'DfT',
                                            ]
                                        ),
                                        organisation_type=[
                                            OrganisationTypeEnumeration.STATUTORY_BODY,
                                        ]
                                    ),
                                    Operator(
                                        id='uic:operator:1170',
                                        version='fxc:v1.0',
                                        public_code=PublicCodeStructure(
                                            value='ATOC'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Association of Train Operating Companies Limited',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'UIC',
                                            ]
                                        ),
                                        validity_period=OrganisationGroupValidityPeriod(
                                            from_date=XmlDateTime(2001, 1, 1, 0, 0, 0, 0, 0),
                                            to_date=XmlDateTime(2020, 1, 1, 0, 0, 0, 0, 0)
                                        ),
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.UK,
                                            ref_principality='iso3166-2:GB-UKM'
                                        )
                                    ),
                                    Operator(
                                        id='uicStation_Management:0070',
                                        version='fxc:v1.0',
                                        public_code=PublicCodeStructure(
                                            value='NR'
                                        ),
                                        name=MultilingualString(
                                            content=[
                                                'Network Rail Limited',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Network Rail',
                                            ]
                                        ),
                                        validity_period=OrganisationGroupValidityPeriod(
                                            from_date=XmlDateTime(2003, 9, 22, 0, 0, 0, 0, 0),
                                            to_date=XmlDateTime(2020, 1, 1, 0, 0, 0, 0, 0)
                                        ),
                                        country_ref=CountryRef(
                                            value='',
                                            ref=IanaCountryTldEnumeration.UK,
                                            ref_principality='iso3166-2:GB-UKM'
                                        )
                                    ),
                                ]
                            ),
                            groups_of_entities=GroupOfEntitiesInFrameRelStructure(
                                choice=[
                                    Layer(
                                        id='fxc:fare_network+fare_products+fare_prices',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Fares and fare prices',
                                            ]
                                        )
                                    ),
                                    Layer(
                                        id='fxc:fare_network',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Fares networks',
                                            ]
                                        )
                                    ),
                                    Layer(
                                        id='fxc:fare_products',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Fares ad fare prices',
                                            ]
                                        )
                                    ),
                                    Layer(
                                        id='fxc:fare_prices',
                                        version='fxc:v1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Fares and fare prices',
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
