from decimal import Decimal
from netex.models.alternative_name import AlternativeName
from netex.models.alternative_names_rel_structure import AlternativeNamesRelStructure
from netex.models.condition_summary import ConditionSummary
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.discounting_rule import DiscountingRule
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.fare_frame import FareFrame
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignment
from netex.models.generic_parameter_assignments_rel_structure import GenericParameterAssignmentsRelStructure
from netex.models.group_ticket import GroupTicket
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.participant_ref import ParticipantRef
from netex.models.price_unit import PriceUnit
from netex.models.price_unit_ref import PriceUnitRef
from netex.models.publication_delivery import PublicationDelivery
from netex.models.purpose_of_grouping import PurposeOfGrouping
from netex.models.resource_frame import ResourceFrame
from netex.models.round_trip import RoundTrip
from netex.models.sales_offer_package import SalesOfferPackage
from netex.models.sales_offer_packages_in_frame_rel_structure import SalesOfferPackagesInFrameRelStructure
from netex.models.tariff_basis_enumeration import TariffBasisEnumeration
from netex.models.type_of_sales_offer_package import TypeOfSalesOfferPackage
from netex.models.type_of_sales_offer_package_ref import TypeOfSalesOfferPackageRef
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.usage_parameter_price import UsageParameterPrice
from netex.models.usage_parameter_prices_rel_structure import UsageParameterPricesRelStructure
from netex.models.usage_parameters_rel_structure import UsageParametersRelStructure
from netex.models.value_set import ValueSet
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2013, 6, 24, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='1080'
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='B1:1080',
                version='1',
                frames=FramesRelStructure(
                    common_frame=[
                        FareFrame(
                            id='B1:TCVP:1080',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'B.1 NRT fare based  example  for RU 1080 - Fare table description ',
                                ]
                            ),
                            sales_offer_packages=SalesOfferPackagesInFrameRelStructure(
                                sales_offer_package=[
                                    SalesOfferPackage(
                                        id='2000',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    ValidBetween(
                                                        from_date=XmlDateTime(2012, 12, 9, 0, 0, 0, 0, 0),
                                                        to_date=XmlDateTime(2099, 12, 31, 24, 0, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='01',
                                        derived_from_version_ref_attribute='0000',
                                        responsibility_set_ref_attribute='1080',
                                        name=MultilingualString(
                                            content=[
                                                'Flexpreis',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'Flexpreis',
                                                        ]
                                                    )
                                                ),
                                                AlternativeName(
                                                    name=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Flexpreis',
                                                        ]
                                                    )
                                                ),
                                                AlternativeName(
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Flexpreis',
                                                        ]
                                                    )
                                                ),
                                                AlternativeName(
                                                    name=MultilingualString(
                                                        lang='ru',
                                                        content=[
                                                            'Flexpreis',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        type_of_sales_offer_package_ref=TypeOfSalesOfferPackageRef(
                                            value='',
                                            version='any',
                                            ref='01'
                                        ),
                                        condition_summary=ConditionSummary(
                                            tariff_basis=TariffBasisEnumeration.ROUTE
                                        ),
                                        validity_parameter_assignments=GenericParameterAssignmentsRelStructure(
                                            generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                GenericParameterAssignment(
                                                    id='2000',
                                                    version='any',
                                                    limitations=UsageParametersRelStructure(
                                                        choice=[
                                                            GroupTicket(
                                                                id='2000',
                                                                version='01',
                                                                prices=UsageParameterPricesRelStructure(
                                                                    usage_parameter_price_ref_or_usage_parameter_price_or_cell_ref=[
                                                                        UsageParameterPrice(
                                                                            id='2000',
                                                                            version='01',
                                                                            price_unit_ref=PriceUnitRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='EUR'
                                                                            ),
                                                                            discounting_rule_ref_or_pricing_rule_ref_or_pricing_rule_dummy=DiscountingRule(
                                                                                id='2000',
                                                                                version='01',
                                                                                discount_as_percentage=Decimal(0)
                                                                            )
                                                                        ),
                                                                    ]
                                                                ),
                                                                minimum_number_of_persons=1,
                                                                maximum_number_of_persons=1
                                                            ),
                                                            RoundTrip(
                                                                id='2000',
                                                                version='any',
                                                                double_single_fare=True
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    SalesOfferPackage(
                                        id='2002',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    ValidBetween(
                                                        from_date=XmlDateTime(2012, 12, 9, 0, 0, 0, 0, 0),
                                                        to_date=XmlDateTime(2099, 12, 31, 24, 0, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='01',
                                        derived_from_version_ref_attribute='0000',
                                        responsibility_set_ref_attribute='1080',
                                        name=MultilingualString(
                                            content=[
                                                'Privatbahnen',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'Chemins de fer priv_         P',
                                                        ]
                                                    )
                                                ),
                                                AlternativeName(
                                                    name=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Privatbahnen',
                                                        ]
                                                    )
                                                ),
                                                AlternativeName(
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Private Railways',
                                                        ]
                                                    )
                                                ),
                                                AlternativeName(
                                                    name=MultilingualString(
                                                        lang='ru',
                                                        content=[
                                                            'Private Railways',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        type_of_sales_offer_package_ref=TypeOfSalesOfferPackageRef(
                                            value='',
                                            version='any',
                                            ref='01'
                                        ),
                                        condition_summary=ConditionSummary(
                                            tariff_basis=TariffBasisEnumeration.ROUTE
                                        ),
                                        validity_parameter_assignments=GenericParameterAssignmentsRelStructure(
                                            generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                GenericParameterAssignment(
                                                    id='2002',
                                                    version='any',
                                                    limitations=UsageParametersRelStructure(
                                                        choice=[
                                                            GroupTicket(
                                                                id='2002',
                                                                version='01',
                                                                prices=UsageParameterPricesRelStructure(
                                                                    usage_parameter_price_ref_or_usage_parameter_price_or_cell_ref=[
                                                                        UsageParameterPrice(
                                                                            id='2002',
                                                                            version='01',
                                                                            price_unit_ref=PriceUnitRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='EUR'
                                                                            ),
                                                                            discounting_rule_ref_or_pricing_rule_ref_or_pricing_rule_dummy=DiscountingRule(
                                                                                id='2002',
                                                                                version='01',
                                                                                discount_as_percentage=Decimal(0)
                                                                            )
                                                                        ),
                                                                    ]
                                                                ),
                                                                minimum_number_of_persons=1,
                                                                maximum_number_of_persons=1
                                                            ),
                                                            RoundTrip(
                                                                id='2002',
                                                                version='any',
                                                                double_single_fare=True
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    SalesOfferPackage(
                                        id='8888',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    ValidBetween(
                                                        from_date=XmlDateTime(2012, 12, 9, 0, 0, 0, 0, 0),
                                                        to_date=XmlDateTime(2099, 12, 31, 24, 0, 0, 0, 0)
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='01',
                                        derived_from_version_ref_attribute='0000',
                                        responsibility_set_ref_attribute='1080',
                                        name=MultilingualString(
                                            content=[
                                                'Privatbahnen',
                                            ]
                                        ),
                                        alternative_names=AlternativeNamesRelStructure(
                                            alternative_name=[
                                                AlternativeName(
                                                    name=MultilingualString(
                                                        lang='fr',
                                                        content=[
                                                            'Made up group',
                                                        ]
                                                    )
                                                ),
                                                AlternativeName(
                                                    name=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Made up group',
                                                        ]
                                                    )
                                                ),
                                                AlternativeName(
                                                    name=MultilingualString(
                                                        lang='en',
                                                        content=[
                                                            'Made up group',
                                                        ]
                                                    )
                                                ),
                                                AlternativeName(
                                                    name=MultilingualString(
                                                        lang='ru',
                                                        content=[
                                                            'Made up group',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        type_of_sales_offer_package_ref=TypeOfSalesOfferPackageRef(
                                            value='',
                                            version='any',
                                            ref='01'
                                        ),
                                        condition_summary=ConditionSummary(
                                            tariff_basis=TariffBasisEnumeration.ROUTE
                                        ),
                                        validity_parameter_assignments=GenericParameterAssignmentsRelStructure(
                                            generic_parameter_assignment_or_generic_parameter_assignment_in_context=[
                                                GenericParameterAssignment(
                                                    id='8888',
                                                    version='any',
                                                    limitations=UsageParametersRelStructure(
                                                        choice=[
                                                            GroupTicket(
                                                                id='8888',
                                                                version='01',
                                                                prices=UsageParameterPricesRelStructure(
                                                                    usage_parameter_price_ref_or_usage_parameter_price_or_cell_ref=[
                                                                        UsageParameterPrice(
                                                                            id='8888',
                                                                            version='01',
                                                                            price_unit_ref=PriceUnitRef(
                                                                                value='',
                                                                                version='any',
                                                                                ref='EUR'
                                                                            ),
                                                                            discounting_rule_ref_or_pricing_rule_ref_or_pricing_rule_dummy=DiscountingRule(
                                                                                id='8888',
                                                                                version='01',
                                                                                discount_as_percentage=Decimal(25)
                                                                            )
                                                                        ),
                                                                    ]
                                                                ),
                                                                minimum_number_of_persons=10,
                                                                maximum_number_of_persons=20
                                                            ),
                                                            RoundTrip(
                                                                id='8888',
                                                                version='any',
                                                                double_single_fare=True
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
                            id='B1:Common:Resources',
                            version='any',
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    PriceUnit(
                                        id='EUR',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Euros',
                                            ]
                                        )
                                    ),
                                    ValueSet(
                                        id='tap:PurposeOfGrouping',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Fare Table Types ',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                PurposeOfGrouping(
                                                    id='tap:distance',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'H DistanceRoute Fare Price Table',
                                                        ]
                                                    )
                                                ),
                                                PurposeOfGrouping(
                                                    id='tap:route',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'I Route Fare Price Table',
                                                        ]
                                                    )
                                                ),
                                                PurposeOfGrouping(
                                                    id='tap:set',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'J Set  Fare Price Table',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        class_of_values=NameOfClass.PURPOSE_OF_GROUPING
                                    ),
                                    ValueSet(
                                        name_of_class_attribute=NameOfClass.TYPE_OF_SALES_OFFER_PACKAGE,
                                        id='tapB1:TypeOfSalesOfferPackage',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Allowed values for TypeOfSalesOfferPackagef  code list B.1.1\nFare type ',
                                            ]
                                        ),
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfSalesOfferPackage(
                                                    id='01',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'TCV Full Fare',
                                                        ]
                                                    )
                                                ),
                                                TypeOfSalesOfferPackage(
                                                    id='02',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Distance Based Fare',
                                                        ]
                                                    )
                                                ),
                                                TypeOfSalesOfferPackage(
                                                    id='03',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Market Fare',
                                                        ]
                                                    )
                                                ),
                                                TypeOfSalesOfferPackage(
                                                    id='04',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Group Fare',
                                                        ]
                                                    )
                                                ),
                                                TypeOfSalesOfferPackage(
                                                    id='05',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Supplement',
                                                        ]
                                                    )
                                                ),
                                                TypeOfSalesOfferPackage(
                                                    id='06',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Surcharge',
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
            ),
        ]
    )
)
