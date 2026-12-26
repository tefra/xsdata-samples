from decimal import Decimal
from netex.models.access_right_in_product import AccessRightInProduct
from netex.models.access_rights_in_product_rel_structure import AccessRightsInProductRelStructure
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.authority import Authority
from netex.models.authority_ref import AuthorityRef
from netex.models.charging_moment import ChargingMoment
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contact_structure import ContactStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.fare_frame import FareFrame
from netex.models.fare_products_in_frame_rel_structure import FareProductsInFrameRelStructure
from netex.models.fare_structure_element import FareStructureElement
from netex.models.fare_structure_element_in_sequence import FareStructureElementInSequence
from netex.models.fare_structure_element_price import FareStructureElementPrice
from netex.models.fare_structure_element_ref import FareStructureElementRef
from netex.models.fare_structure_element_refs_rel_structure import FareStructureElementRefsRelStructure
from netex.models.fare_structure_elements_in_sequence_rel_structure import FareStructureElementsInSequenceRelStructure
from netex.models.fare_structure_elements_rel_structure import FareStructureElementsRelStructure
from netex.models.fare_table_ref import FareTableRef
from netex.models.fare_tables_in_frame_rel_structure import FareTablesInFrameRelStructure
from netex.models.frequency_of_use import FrequencyOfUse
from netex.models.frequency_of_use_type_enumeration import FrequencyOfUseTypeEnumeration
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignment
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignmentsRelStructure
from netex.models.interchanging import Interchanging
from netex.models.logical_operation_enumeration import LogicalOperationEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.preassigned_fare_product import PreassignedFareProduct
from netex.models.preassigned_fare_product_ref import PreassignedFareProductRef
from netex.models.priceable_object_refs_rel_structure import PriceableObjectRefsRelStructure
from netex.models.priceable_object_version_structure import CellsRelStructure
from netex.models.priceable_object_version_structure import FareTable
from netex.models.priceable_object_version_structure import FareTablesRelStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.purchase_moment_enumeration import PurchaseMomentEnumeration
from netex.models.purchase_window import PurchaseWindow
from netex.models.resource_frame import ResourceFrame
from netex.models.resource_frame_ref import ResourceFrameRef
from netex.models.service_frame import ServiceFrame
from netex.models.service_frame_ref import ServiceFrameRef
from netex.models.tariff import Tariff
from netex.models.tariff_zone import TariffZone
from netex.models.tariff_zone_ref import TariffZoneRef
from netex.models.tariff_zones_in_frame_rel_structure import TariffZonesInFrameRelStructure
from netex.models.tariffs_in_frame_rel_structure import TariffsInFrameRelStructure
from netex.models.type_of_access_right_assignment_ref import TypeOfAccessRightAssignmentRef
from netex.models.type_of_frame_ref import TypeOfFrameRef
from netex.models.type_of_tariff import TypeOfTariff
from netex.models.type_of_tariff_ref import TypeOfTariffRef
from netex.models.types_of_frame_rel_structure import TypeOfFrame
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.usage_parameters_rel_structure import UsageParametersRelStructure
from netex.models.validable_element import ValidableElement
from netex.models.validable_element_ref import ValidableElementRef
from netex.models.validable_elements_rel_structure import ValidableElementsRelStructure
from netex.models.validity_parameters_rel_structure import ValidityParametersRelStructure
from netex.models.value_set import ValueSet
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.version_frame_refs_rel_structure import VersionFrameRefsRelStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2001, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_refresh_interval=XmlDuration("P3M"),
    description=MultilingualString(
        content=[
            'Example 7 of GTFS Agency Fare  data',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='mygtfsxm:CompositeFrame:DTA',
                version='1',
                name=MultilingualString(
                    content=[
                        'GTFS Example 7 : Zonal  fare  structure',
                    ]
                ),
                type_of_frame_ref=TypeOfFrameRef(
                    value='',
                    version='gtfs:1.5',
                    ref='gtfs:GTFS_profile@composite'
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='mygtfsxm',
                            xmlns='mygtfsxm',
                            xmlns_url='http://www.demoagency.com/',
                            description=MultilingualString(
                                content=[
                                    'Demo Agency',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='mygtfsxm'
                    ),
                    default_currency='USD'
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='mygtfsxm:DTA@agency',
                            version='1.0',
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Authority(
                                        id='mygtfsxm:DTA',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Demo Transit Authority',
                                            ]
                                        ),
                                        contact_details=ContactStructure(
                                            url='http://code.google.com/p/googletransitdatafeed/wiki/FareExamples'
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='mygtfsxm:DTA@network',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'TARIFF ZONEs - these could be external references but are declared explicitly here for  clarity ',
                                ]
                            ),
                            tariff_zones=TariffZonesInFrameRelStructure(
                                tariff_zone_dummy=[
                                    TariffZone(
                                        id='mygtfsxm:1',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Zone 1',
                                            ]
                                        )
                                    ),
                                    TariffZone(
                                        id='mygtfsxm:2',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Zone 2',
                                            ]
                                        )
                                    ),
                                    TariffZone(
                                        id='mygtfsxm:3',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Zone 3',
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        FareFrame(
                            id='mygtfsxm:DTA',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        ValidBetween(
                                            from_date=XmlDateTime(2011, 12, 30, 0, 0, 0, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            version='1.0',
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ResourceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='mygtfsxm:DTA@agency'
                                    ),
                                    ServiceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='mygtfsxm:DTA@network'
                                    ),
                                ]
                            ),
                            transport_organisation_ref=AuthorityRef(
                                value='',
                                ref='mygtfsxm:Authority:DTA'
                            ),
                            tariffs=TariffsInFrameRelStructure(
                                tariff=[
                                    Tariff(
                                        id='mygtfsxm:BOILERPLATE_ZS',
                                        version='any',
                                        type_of_tariff_ref=TypeOfTariffRef(
                                            value='',
                                            version='gtfs:1.5',
                                            ref='gtfs:zone_sequence'
                                        ),
                                        fare_structure_elements=FareStructureElementsRelStructure(
                                            fare_structure_element_ref_or_fare_structure_element=[
                                                FareStructureElement(
                                                    id='myfares:BOILERPLATE_ZS@access',
                                                    version='1.0',
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:BOILERPLATE_ZS@access-1',
                                                        version='1.0',
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='fxc:can_access',
                                                            version_ref='fxc:v1.0'
                                                        ),
                                                        validity_parameter_grouping_type=LogicalOperationEnumeration.AND,
                                                        validity_parameters=ValidityParametersRelStructure(
                                                            choice=[
                                                                ValidityParametersRelStructure.VehicleModes(
                                                                    value=[
                                                                        AllPublicTransportModesEnumeration.BUS,
                                                                    ]
                                                                ),
                                                                AuthorityRef(
                                                                    value='',
                                                                    ref='mygtfsxm:Authority:DTA'
                                                                ),
                                                            ]
                                                        ),
                                                        includes_grouping_type=LogicalOperationEnumeration.XOR,
                                                        includes=GenericParameterAssignmentsRelStructure(
                                                            generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                                GenericParameterAssignment(
                                                                    id='mygtfsxm:BOILERPLATE_ZS@access@details-1',
                                                                    version='any',
                                                                    fare_structure_element_ref=FareStructureElementRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='mygtfsxm:F1'
                                                                    )
                                                                ),
                                                                GenericParameterAssignment(
                                                                    id='mygtfsxm:BOILERPLATE_ZS@access@details-2',
                                                                    version='any',
                                                                    fare_structure_element_ref=FareStructureElementRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='mygtfsxm:F2'
                                                                    )
                                                                ),
                                                                GenericParameterAssignment(
                                                                    id='mygtfsxm:BOILERPLATE_ZS@access@details-3',
                                                                    version='any',
                                                                    fare_structure_element_ref=FareStructureElementRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='mygtfsxm:F3'
                                                                    )
                                                                ),
                                                                GenericParameterAssignment(
                                                                    id='mygtfsxm:BOILERPLATE_ZS@access@details-4',
                                                                    version='any',
                                                                    fare_structure_element_ref=FareStructureElementRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='mygtfsxm:F4'
                                                                    )
                                                                ),
                                                                GenericParameterAssignment(
                                                                    id='mygtfsxm:BOILERPLATE_ZS@access@details-5',
                                                                    version='any',
                                                                    fare_structure_element_ref=FareStructureElementRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='mygtfsxm:F5'
                                                                    )
                                                                ),
                                                                GenericParameterAssignment(
                                                                    id='mygtfsxm:BOILERPLATE_ZS@access@details-6',
                                                                    version='any',
                                                                    fare_structure_element_ref=FareStructureElementRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='mygtfsxm:F6'
                                                                    )
                                                                ),
                                                                GenericParameterAssignment(
                                                                    id='mygtfsxm:BOILERPLATE_ZS@access@details-7',
                                                                    version='any',
                                                                    fare_structure_element_ref=FareStructureElementRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='mygtfsxm:F7'
                                                                    )
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='myfares:BOILERPLATE_ZS@conditions_of_travel',
                                                    version='1.0',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Conditions of travel',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignment(
                                                        id='myfares:BOILERPLATE_ZS@conditions_of_travel-1',
                                                        version='1.0',
                                                        name=MultilingualString(
                                                            content=[
                                                                'Conditions of travel',
                                                            ]
                                                        ),
                                                        type_of_access_right_assignment_ref=TypeOfAccessRightAssignmentRef(
                                                            value='',
                                                            ref='fxc:condition_of_use',
                                                            version_ref='fxc:v1.0'
                                                        ),
                                                        limitation_grouping_type=LogicalOperationEnumeration.AND,
                                                        limitations=UsageParametersRelStructure(
                                                            choice=[
                                                                FrequencyOfUse(
                                                                    id='mygtfsxm:BOILERPLATE_ZS@frequency',
                                                                    version='any',
                                                                    name=MultilingualString(
                                                                        content=[
                                                                            'Unlimited transfers',
                                                                        ]
                                                                    ),
                                                                    frequency_of_use_type=FrequencyOfUseTypeEnumeration.UNLIMITED
                                                                ),
                                                                Interchanging(
                                                                    id='mygtfsxm:BOILERPLATE_ZS@interchanging',
                                                                    version='any',
                                                                    can_interchange=True
                                                                ),
                                                                PurchaseWindow(
                                                                    id='mygtfsxm:BOILERPLATE_ZS@purchase',
                                                                    version='any',
                                                                    purchase_moment=[
                                                                        PurchaseMomentEnumeration.BEFORE_BOARDING,
                                                                    ]
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='mygtfsxm:1',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Zone 1',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignmentsRelStructure(
                                                        generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                            GenericParameterAssignment(
                                                                id='mygtfsxm:1-1',
                                                                version='any',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Use of Zone 1',
                                                                    ]
                                                                ),
                                                                validity_parameters=ValidityParametersRelStructure(
                                                                    choice=[
                                                                        TariffZoneRef(
                                                                            value='',
                                                                            version='any',
                                                                            ref='mygtfsxm:1'
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='mygtfsxm:2',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Zone 2',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignmentsRelStructure(
                                                        generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                            GenericParameterAssignment(
                                                                id='mygtfsxm:2-1',
                                                                version='any',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Use of Zone 2',
                                                                    ]
                                                                ),
                                                                validity_parameters=ValidityParametersRelStructure(
                                                                    choice=[
                                                                        TariffZoneRef(
                                                                            value='',
                                                                            version='any',
                                                                            ref='mygtfsxm:2'
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='mygtfsxm:3',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Zone 3',
                                                        ]
                                                    ),
                                                    validity_parameter_assignments_or_generic_parameter_assignment_or_generic_parameter_assignment_in_context=GenericParameterAssignmentsRelStructure(
                                                        generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                            GenericParameterAssignment(
                                                                id='mygtfsxm:3-1',
                                                                version='any',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Use of Zone 3',
                                                                    ]
                                                                ),
                                                                validity_parameters=ValidityParametersRelStructure(
                                                                    choice=[
                                                                        TariffZoneRef(
                                                                            value='',
                                                                            version='any',
                                                                            ref='mygtfsxm:3'
                                                                        ),
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='mygtfsxm:F1',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'F1 = Sequence 1,2,3',
                                                        ]
                                                    ),
                                                    fare_structure_elements_in_sequence=FareStructureElementsInSequenceRelStructure(
                                                        fare_structure_element_in_sequence_or_controllable_element_in_sequence=[
                                                            FareStructureElementInSequence(
                                                                id='mygtfsxm:F1-1',
                                                                version='any',
                                                                is_first_in_sequence=True,
                                                                fare_structure_element_ref=FareStructureElementRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mygtfsxm:1'
                                                                )
                                                            ),
                                                            FareStructureElementInSequence(
                                                                id='mygtfsxm:F1-2',
                                                                version='any',
                                                                fare_structure_element_ref=FareStructureElementRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mygtfsxm:2'
                                                                )
                                                            ),
                                                            FareStructureElementInSequence(
                                                                id='mygtfsxm:F1-3',
                                                                version='any',
                                                                is_last_in_sequence=True,
                                                                fare_structure_element_ref=FareStructureElementRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mygtfsxm:3'
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='mygtfsxm:F2',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'F2 = Sequence 1,2 ',
                                                        ]
                                                    ),
                                                    fare_structure_elements_in_sequence=FareStructureElementsInSequenceRelStructure(
                                                        fare_structure_element_in_sequence_or_controllable_element_in_sequence=[
                                                            FareStructureElementInSequence(
                                                                id='mygtfsxm:F2-1',
                                                                version='any',
                                                                is_first_in_sequence=True,
                                                                fare_structure_element_ref=FareStructureElementRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mygtfsxm:1'
                                                                )
                                                            ),
                                                            FareStructureElementInSequence(
                                                                id='mygtfsxm:F2-2',
                                                                version='any',
                                                                is_last_in_sequence=True,
                                                                fare_structure_element_ref=FareStructureElementRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mygtfsxm:2'
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='mygtfsxm:F3',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'F3 = Sequence 1,3 ',
                                                        ]
                                                    ),
                                                    fare_structure_elements_in_sequence=FareStructureElementsInSequenceRelStructure(
                                                        fare_structure_element_in_sequence_or_controllable_element_in_sequence=[
                                                            FareStructureElementInSequence(
                                                                id='mygtfsxm:F3-1',
                                                                version='any',
                                                                is_first_in_sequence=True,
                                                                fare_structure_element_ref=FareStructureElementRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mygtfsxm:1'
                                                                )
                                                            ),
                                                            FareStructureElementInSequence(
                                                                id='mygtfsxm:F3-2',
                                                                version='any',
                                                                is_last_in_sequence=True,
                                                                fare_structure_element_ref=FareStructureElementRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mygtfsxm:3'
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='mygtfsxm:F4',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'F4 = Sequence 2,3 ',
                                                        ]
                                                    ),
                                                    fare_structure_elements_in_sequence=FareStructureElementsInSequenceRelStructure(
                                                        fare_structure_element_in_sequence_or_controllable_element_in_sequence=[
                                                            FareStructureElementInSequence(
                                                                id='mygtfsxm:F4-1',
                                                                version='any',
                                                                is_first_in_sequence=True,
                                                                fare_structure_element_ref=FareStructureElementRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mygtfsxm:1'
                                                                )
                                                            ),
                                                            FareStructureElementInSequence(
                                                                id='mygtfsxm:F4-2',
                                                                version='any',
                                                                is_last_in_sequence=True,
                                                                fare_structure_element_ref=FareStructureElementRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mygtfsxm:3'
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='mygtfsxm:F5',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'F5 = Zone 1  only ',
                                                        ]
                                                    ),
                                                    fare_structure_elements_in_sequence=FareStructureElementsInSequenceRelStructure(
                                                        fare_structure_element_in_sequence_or_controllable_element_in_sequence=[
                                                            FareStructureElementInSequence(
                                                                id='mygtfsxm:F5-1',
                                                                version='any',
                                                                is_first_in_sequence=True,
                                                                is_last_in_sequence=True,
                                                                fare_structure_element_ref=FareStructureElementRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mygtfsxm:1'
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='mygtfsxm:F6',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'F6 =   Zone 2  only ',
                                                        ]
                                                    ),
                                                    fare_structure_elements_in_sequence=FareStructureElementsInSequenceRelStructure(
                                                        fare_structure_element_in_sequence_or_controllable_element_in_sequence=[
                                                            FareStructureElementInSequence(
                                                                id='mygtfsxm:F6-1',
                                                                version='any',
                                                                is_first_in_sequence=True,
                                                                is_last_in_sequence=True,
                                                                fare_structure_element_ref=FareStructureElementRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mygtfsxm:2'
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                FareStructureElement(
                                                    id='mygtfsxm:F7',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'F7 =     Zone 3  only ',
                                                        ]
                                                    ),
                                                    fare_structure_elements_in_sequence=FareStructureElementsInSequenceRelStructure(
                                                        fare_structure_element_in_sequence_or_controllable_element_in_sequence=[
                                                            FareStructureElementInSequence(
                                                                id='mygtfsxm:F7-1',
                                                                version='any',
                                                                is_first_in_sequence=True,
                                                                is_last_in_sequence=True,
                                                                fare_structure_element_ref=FareStructureElementRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mygtfsxm:3'
                                                                )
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
                                                    version='any',
                                                    ref='mygtfsxm:BOILERPLATE_ZS'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_products=FareProductsInFrameRelStructure(
                                fare_product_dummy=[
                                    PreassignedFareProduct(
                                        id='mygtfsxm:BOILERPLATE_ZS',
                                        version='any',
                                        validable_elements=ValidableElementsRelStructure(
                                            validable_element_ref_or_validable_element=[
                                                ValidableElement(
                                                    id='mygtfsxm:trip',
                                                    version='any',
                                                    fare_structure_elements=FareStructureElementRefsRelStructure(
                                                        fare_structure_element_ref=[
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:BOILERPLATE_ZS@access'
                                                            ),
                                                            FareStructureElementRef(
                                                                value='',
                                                                version='1.0',
                                                                ref='myfares:BOILERPLATE_ZS@conditions_of_travel'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        access_rights_in_product=AccessRightsInProductRelStructure(
                                            access_right_in_product_ref_or_access_right_in_product=[
                                                AccessRightInProduct(
                                                    id='mygtfsxm:BOILERPLATE_ZS-1',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'A trip on the network',
                                                        ]
                                                    ),
                                                    validable_element_ref=ValidableElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:trip'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            fare_tables=FareTablesInFrameRelStructure(
                                fare_table_dummy=[
                                    FareTable(
                                        id='mygtfsxm:BOILERPLATE_ZS',
                                        version='any',
                                        prices_for=PriceableObjectRefsRelStructure(
                                            choice=[
                                                PreassignedFareProductRef(
                                                    value='',
                                                    version='any',
                                                    ref='mygtfsxm:BOILERPLATE_ZS'
                                                ),
                                            ]
                                        ),
                                        cells=CellsRelStructure(
                                            choice=[
                                                FareStructureElementPrice(
                                                    id='mygtfsxm:F1',
                                                    version='any',
                                                    amount=Decimal('4.15'),
                                                    currency='USD',
                                                    fare_structure_element_ref=FareStructureElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:F1'
                                                    )
                                                ),
                                                FareStructureElementPrice(
                                                    id='mygtfsxm:F2',
                                                    version='any',
                                                    amount=Decimal('2.20'),
                                                    currency='USD',
                                                    fare_structure_element_ref=FareStructureElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:F2'
                                                    )
                                                ),
                                                FareStructureElementPrice(
                                                    id='mygtfsxm:F3',
                                                    version='any',
                                                    amount=Decimal('2.20'),
                                                    currency='USD',
                                                    fare_structure_element_ref=FareStructureElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:F3'
                                                    )
                                                ),
                                                FareStructureElementPrice(
                                                    id='mygtfsxm:F4',
                                                    version='any',
                                                    amount=Decimal('2.95'),
                                                    currency='USD',
                                                    fare_structure_element_ref=FareStructureElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:F4'
                                                    )
                                                ),
                                                FareStructureElementPrice(
                                                    id='mygtfsxm:F5',
                                                    version='any',
                                                    amount=Decimal('1.25'),
                                                    currency='USD',
                                                    fare_structure_element_ref=FareStructureElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:F5'
                                                    )
                                                ),
                                                FareStructureElementPrice(
                                                    id='mygtfsxm:F6',
                                                    version='any',
                                                    amount=Decimal('1.95'),
                                                    currency='USD',
                                                    fare_structure_element_ref=FareStructureElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:F6'
                                                    )
                                                ),
                                                FareStructureElementPrice(
                                                    id='mygtfsxm:F7',
                                                    version='any',
                                                    amount=Decimal('1.95'),
                                                    currency='USD',
                                                    fare_structure_element_ref=FareStructureElementRef(
                                                        value='',
                                                        version='any',
                                                        ref='mygtfsxm:F7'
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
            ResourceFrame(
                id='gtfs:ResourceFrame:GTFS',
                version='gtfs:1.5',
                name=MultilingualString(
                    content=[
                        'Built-in GTFS Code Values',
                    ]
                ),
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='gtfs',
                            xmlns='gtfs',
                            xmlns_url='http://www.google.com/transit/gtfs',
                            description=MultilingualString(
                                content=[
                                    'GTFS code values',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='gtfs'
                    )
                ),
                types_of_value=TypesOfValueInFrameRelStructure(
                    choice=[
                        ValueSet(
                            id='gtfs:Charging_Moments',
                            version='gtfs:1.5',
                            name=MultilingualString(
                                content=[
                                    'GTFS Built in  Charging Methods: FareAttribute@payment_method',
                                ]
                            ),
                            values=TypesOfValueRelStructure(
                                type_of_value_or_type_of_entity=[
                                    ChargingMoment(
                                        id='gtfs:0',
                                        version='gtfs:1.5',
                                        name=MultilingualString(
                                            content=[
                                                'Pay on Boarding',
                                            ]
                                        )
                                    ),
                                    ChargingMoment(
                                        id='gtfs:1',
                                        version='gtfs:1.5',
                                        name=MultilingualString(
                                            content=[
                                                'Fare must be paid before boarding',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            class_of_values=NameOfClass.CHARGING_MOMENT
                        ),
                        ValueSet(
                            id='gtfs:GTFS_Types_of_Frame',
                            version='gtfs:1.5',
                            name=MultilingualString(
                                content=[
                                    'GTFS Built in Types of Frame',
                                ]
                            ),
                            values=TypesOfValueRelStructure(
                                type_of_value_or_type_of_entity=[
                                    TypeOfFrame(
                                        id='gtfs:GTFS_profile@composite',
                                        changed=XmlDateTime(2011, 1, 20, 0, 0, 0),
                                        version='gtfs:1.5',
                                        name=MultilingualString(
                                            content=[
                                                'GTFS Built in Types of Frame - flat fare structure',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            class_of_values=NameOfClass.TYPE_OF_FRAME
                        ),
                        ValueSet(
                            id='gtfs:GTFS_Types_of_Tariff',
                            version='gtfs:1.5',
                            name=MultilingualString(
                                content=[
                                    'GTFS Built in Types of Frame',
                                ]
                            ),
                            values=TypesOfValueRelStructure(
                                type_of_value_or_type_of_entity=[
                                    TypeOfTariff(
                                        id='gtfs:flat',
                                        changed=XmlDateTime(2011, 1, 20, 0, 0, 0),
                                        version='gtfs:1.5',
                                        name=MultilingualString(
                                            content=[
                                                'GTFS Built in Types of Tariff - flat fare  ',
                                            ]
                                        )
                                    ),
                                    TypeOfTariff(
                                        id='gtfs:point_to_point',
                                        changed=XmlDateTime(2011, 1, 20, 0, 0, 0),
                                        version='gtfs:1.5',
                                        name=MultilingualString(
                                            content=[
                                                'GTFS Built in Types of Tariff - fpoint to point',
                                            ]
                                        )
                                    ),
                                    TypeOfTariff(
                                        id='gtfs:zone_sequence',
                                        changed=XmlDateTime(2011, 1, 20, 0, 0, 0),
                                        version='gtfs:1.5',
                                        name=MultilingualString(
                                            content=[
                                                'GTFS Built in Types of Tariff - zone sequence ',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            class_of_values=NameOfClass.TYPE_OF_TARIFF
                        ),
                    ]
                )
            ),
        ]
    )
)
