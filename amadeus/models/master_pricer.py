from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

__NAMESPACE__ = "http://xml.amadeus.com/FMPTBQ_15_3_1A"


@dataclass(kw_only=True)
class FareMasterPricerTravelBoardSearch:
    class Meta:
        name = "Fare_MasterPricerTravelBoardSearch"
        namespace = "http://xml.amadeus.com/FMPTBQ_15_3_1A"

    number_of_unit: FareMasterPricerTravelBoardSearch.NumberOfUnit | None = (
        field(
            default=None,
            metadata={
                "name": "numberOfUnit",
                "type": "Element",
            },
        )
    )
    global_options: FareMasterPricerTravelBoardSearch.GlobalOptions | None = (
        field(
            default=None,
            metadata={
                "name": "globalOptions",
                "type": "Element",
            },
        )
    )
    pax_reference: list[FareMasterPricerTravelBoardSearch.PaxReference] = (
        field(
            default_factory=list,
            metadata={
                "name": "paxReference",
                "type": "Element",
                "max_occurs": 6,
            },
        )
    )
    customer_ref: FareMasterPricerTravelBoardSearch.CustomerRef | None = field(
        default=None,
        metadata={
            "name": "customerRef",
            "type": "Element",
        },
    )
    form_of_payment_by_passenger: list[
        FareMasterPricerTravelBoardSearch.FormOfPaymentByPassenger
    ] = field(
        default_factory=list,
        metadata={
            "name": "formOfPaymentByPassenger",
            "type": "Element",
            "max_occurs": 60,
        },
    )
    solution_family: list[FareMasterPricerTravelBoardSearch.SolutionFamily] = (
        field(
            default_factory=list,
            metadata={
                "name": "solutionFamily",
                "type": "Element",
                "max_occurs": 20,
            },
        )
    )
    passenger_info_grp: list[
        FareMasterPricerTravelBoardSearch.PassengerInfoGrp
    ] = field(
        default_factory=list,
        metadata={
            "name": "passengerInfoGrp",
            "type": "Element",
            "max_occurs": 9,
        },
    )
    fare_families: list[FareMasterPricerTravelBoardSearch.FareFamilies] = (
        field(
            default_factory=list,
            metadata={
                "name": "fareFamilies",
                "type": "Element",
                "max_occurs": 20,
            },
        )
    )
    fare_options: FareMasterPricerTravelBoardSearch.FareOptions | None = field(
        default=None,
        metadata={
            "name": "fareOptions",
            "type": "Element",
        },
    )
    price_to_beat: FareMasterPricerTravelBoardSearch.PriceToBeat | None = (
        field(
            default=None,
            metadata={
                "name": "priceToBeat",
                "type": "Element",
            },
        )
    )
    tax_info: list[FareMasterPricerTravelBoardSearch.TaxInfo] = field(
        default_factory=list,
        metadata={
            "name": "taxInfo",
            "type": "Element",
            "max_occurs": 9,
        },
    )
    travel_flight_info: (
        FareMasterPricerTravelBoardSearch.TravelFlightInfo | None
    ) = field(
        default=None,
        metadata={
            "name": "travelFlightInfo",
            "type": "Element",
        },
    )
    value_search: list[FareMasterPricerTravelBoardSearch.ValueSearch] = field(
        default_factory=list,
        metadata={
            "name": "valueSearch",
            "type": "Element",
            "max_occurs": 99,
        },
    )
    buckets: list[FareMasterPricerTravelBoardSearch.Buckets] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 10,
        },
    )
    itinerary: list[FareMasterPricerTravelBoardSearch.Itinerary] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 18,
        },
    )
    ticket_change_info: (
        FareMasterPricerTravelBoardSearch.TicketChangeInfo | None
    ) = field(
        default=None,
        metadata={
            "name": "ticketChangeInfo",
            "type": "Element",
        },
    )
    combination_fare_families: list[
        FareMasterPricerTravelBoardSearch.CombinationFareFamilies
    ] = field(
        default_factory=list,
        metadata={
            "name": "combinationFareFamilies",
            "type": "Element",
            "max_occurs": 2000,
        },
    )
    fee_option: list[FareMasterPricerTravelBoardSearch.FeeOption] = field(
        default_factory=list,
        metadata={
            "name": "feeOption",
            "type": "Element",
            "max_occurs": 9,
        },
    )
    office_id_details: list[
        FareMasterPricerTravelBoardSearch.OfficeIdDetails
    ] = field(
        default_factory=list,
        metadata={
            "name": "officeIdDetails",
            "type": "Element",
            "max_occurs": 20,
        },
    )

    @dataclass(kw_only=True)
    class NumberOfUnit:
        unit_number_detail: list[
            FareMasterPricerTravelBoardSearch.NumberOfUnit.UnitNumberDetail
        ] = field(
            default_factory=list,
            metadata={
                "name": "unitNumberDetail",
                "type": "Element",
                "min_occurs": 1,
                "max_occurs": 20,
            },
        )

        @dataclass(kw_only=True)
        class UnitNumberDetail:
            number_of_units: Decimal = field(
                metadata={
                    "name": "numberOfUnits",
                    "type": "Element",
                }
            )
            type_of_unit: str = field(
                metadata={
                    "name": "typeOfUnit",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                }
            )

    @dataclass(kw_only=True)
    class GlobalOptions:
        selection_details: list[
            FareMasterPricerTravelBoardSearch.GlobalOptions.SelectionDetails
        ] = field(
            default_factory=list,
            metadata={
                "name": "selectionDetails",
                "type": "Element",
                "min_occurs": 1,
                "max_occurs": 10,
            },
        )

        @dataclass(kw_only=True)
        class SelectionDetails:
            option: str = field(
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                }
            )
            option_information: str | None = field(
                default=None,
                metadata={
                    "name": "optionInformation",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 35,
                },
            )

    @dataclass(kw_only=True)
    class PaxReference:
        ptc: list[str] = field(
            default_factory=list,
            metadata={
                "type": "Element",
                "max_occurs": 3,
                "min_length": 1,
                "max_length": 6,
            },
        )
        traveller: list[
            FareMasterPricerTravelBoardSearch.PaxReference.Traveller
        ] = field(
            default_factory=list,
            metadata={
                "type": "Element",
                "min_occurs": 1,
                "max_occurs": 9,
            },
        )

        @dataclass(kw_only=True)
        class Traveller:
            ref: Decimal = field(
                metadata={
                    "type": "Element",
                }
            )
            infant_indicator: str | None = field(
                default=None,
                metadata={
                    "name": "infantIndicator",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 1,
                },
            )

    @dataclass(kw_only=True)
    class CustomerRef:
        customer_references: list[
            FareMasterPricerTravelBoardSearch.CustomerRef.CustomerReferences
        ] = field(
            default_factory=list,
            metadata={
                "name": "customerReferences",
                "type": "Element",
                "min_occurs": 1,
                "max_occurs": 20,
            },
        )

        @dataclass(kw_only=True)
        class CustomerReferences:
            reference_qualifier: str = field(
                metadata={
                    "name": "referenceQualifier",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                }
            )
            reference_number: str | None = field(
                default=None,
                metadata={
                    "name": "referenceNumber",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 35,
                },
            )
            reference_party_name: str | None = field(
                default=None,
                metadata={
                    "name": "referencePartyName",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 35,
                },
            )
            traveller_reference_nbr: str | None = field(
                default=None,
                metadata={
                    "name": "travellerReferenceNbr",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 10,
                },
            )

    @dataclass(kw_only=True)
    class FormOfPaymentByPassenger:
        form_of_payment_details: FareMasterPricerTravelBoardSearch.FormOfPaymentByPassenger.FormOfPaymentDetails = field(
            metadata={
                "name": "formOfPaymentDetails",
                "type": "Element",
            }
        )
        passenger_fee_reference: (
            FareMasterPricerTravelBoardSearch.FormOfPaymentByPassenger.PassengerFeeReference
            | None
        ) = field(
            default=None,
            metadata={
                "name": "passengerFeeReference",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class FormOfPaymentDetails:
            form_of_payment_details: list[
                FareMasterPricerTravelBoardSearch.FormOfPaymentByPassenger.FormOfPaymentDetails.FormOfPaymentDetailsInner
            ] = field(
                default_factory=list,
                metadata={
                    "name": "formOfPaymentDetails",
                    "type": "Element",
                    "max_occurs": 9,
                },
            )

            @dataclass(kw_only=True)
            class FormOfPaymentDetailsInner:
                type_value: str = field(
                    metadata={
                        "name": "type",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    }
                )
                charged_amount: Decimal | None = field(
                    default=None,
                    metadata={
                        "name": "chargedAmount",
                        "type": "Element",
                    },
                )
                credit_card_number: str | None = field(
                    default=None,
                    metadata={
                        "name": "creditCardNumber",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 20,
                    },
                )

        @dataclass(kw_only=True)
        class PassengerFeeReference:
            passenger_fee_ref_type: str | None = field(
                default=None,
                metadata={
                    "name": "passengerFeeRefType",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            passenger_fee_ref_number: Decimal | None = field(
                default=None,
                metadata={
                    "name": "passengerFeeRefNumber",
                    "type": "Element",
                },
            )
            other_characteristics: (
                FareMasterPricerTravelBoardSearch.FormOfPaymentByPassenger.PassengerFeeReference.OtherCharacteristics
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "otherCharacteristics",
                    "type": "Element",
                },
            )

            @dataclass(kw_only=True)
            class OtherCharacteristics:
                passenger_fee_ref_qualif: str | None = field(
                    default=None,
                    metadata={
                        "name": "passengerFeeRefQualif",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )

    @dataclass(kw_only=True)
    class SolutionFamily:
        value_qualifier: str | None = field(
            default=None,
            metadata={
                "name": "valueQualifier",
                "type": "Element",
                "min_length": 1,
                "max_length": 3,
            },
        )
        value: Decimal | None = field(
            default=None,
            metadata={
                "type": "Element",
            },
        )
        fare_details: (
            FareMasterPricerTravelBoardSearch.SolutionFamily.FareDetails | None
        ) = field(
            default=None,
            metadata={
                "name": "fareDetails",
                "type": "Element",
            },
        )
        identity_number: str | None = field(
            default=None,
            metadata={
                "name": "identityNumber",
                "type": "Element",
                "min_length": 1,
                "max_length": 35,
            },
        )
        fare_type_grouping: (
            FareMasterPricerTravelBoardSearch.SolutionFamily.FareTypeGrouping
            | None
        ) = field(
            default=None,
            metadata={
                "name": "fareTypeGrouping",
                "type": "Element",
            },
        )
        rate_category: str | None = field(
            default=None,
            metadata={
                "name": "rateCategory",
                "type": "Element",
                "min_length": 1,
                "max_length": 35,
            },
        )

        @dataclass(kw_only=True)
        class FareDetails:
            qualifier: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            rate: Decimal | None = field(
                default=None,
                metadata={
                    "type": "Element",
                },
            )
            country: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            fare_category: str | None = field(
                default=None,
                metadata={
                    "name": "fareCategory",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )

        @dataclass(kw_only=True)
        class FareTypeGrouping:
            pricing_group: str | None = field(
                default=None,
                metadata={
                    "name": "pricingGroup",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 35,
                },
            )

    @dataclass(kw_only=True)
    class PassengerInfoGrp:
        passenger_reference: FareMasterPricerTravelBoardSearch.PassengerInfoGrp.PassengerReference = field(
            metadata={
                "name": "passengerReference",
                "type": "Element",
            }
        )
        psg_details_info: list[
            FareMasterPricerTravelBoardSearch.PassengerInfoGrp.PsgDetailsInfo
        ] = field(
            default_factory=list,
            metadata={
                "name": "psgDetailsInfo",
                "type": "Element",
                "max_occurs": 2,
            },
        )

        @dataclass(kw_only=True)
        class PassengerReference:
            segment_control_details: list[
                FareMasterPricerTravelBoardSearch.PassengerInfoGrp.PassengerReference.SegmentControlDetails
            ] = field(
                default_factory=list,
                metadata={
                    "name": "segmentControlDetails",
                    "type": "Element",
                    "max_occurs": 9,
                },
            )

            @dataclass(kw_only=True)
            class SegmentControlDetails:
                quantity: Decimal | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                    },
                )

        @dataclass(kw_only=True)
        class PsgDetailsInfo:
            discount_ptc: FareMasterPricerTravelBoardSearch.PassengerInfoGrp.PsgDetailsInfo.DiscountPtc = field(
                metadata={
                    "name": "discountPtc",
                    "type": "Element",
                }
            )
            flequent_flyer_details: (
                FareMasterPricerTravelBoardSearch.PassengerInfoGrp.PsgDetailsInfo.FlequentFlyerDetails
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "flequentFlyerDetails",
                    "type": "Element",
                },
            )

            @dataclass(kw_only=True)
            class DiscountPtc:
                value_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "valueQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                value: Decimal | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                    },
                )

            @dataclass(kw_only=True)
            class FlequentFlyerDetails:
                frequent_traveller_details: list[
                    FareMasterPricerTravelBoardSearch.PassengerInfoGrp.PsgDetailsInfo.FlequentFlyerDetails.FrequentTravellerDetails
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "frequentTravellerDetails",
                        "type": "Element",
                        "min_occurs": 1,
                        "max_occurs": 99,
                    },
                )

                @dataclass(kw_only=True)
                class FrequentTravellerDetails:
                    carrier: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 35,
                        },
                    )
                    number: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 28,
                        },
                    )
                    customer_reference: str | None = field(
                        default=None,
                        metadata={
                            "name": "customerReference",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 10,
                        },
                    )
                    status: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )
                    tier_level: str | None = field(
                        default=None,
                        metadata={
                            "name": "tierLevel",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 35,
                        },
                    )
                    priority_code: str | None = field(
                        default=None,
                        metadata={
                            "name": "priorityCode",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 12,
                        },
                    )
                    tier_description: str | None = field(
                        default=None,
                        metadata={
                            "name": "tierDescription",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 35,
                        },
                    )
                    company_code: str | None = field(
                        default=None,
                        metadata={
                            "name": "companyCode",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 35,
                        },
                    )
                    customer_value: Decimal | None = field(
                        default=None,
                        metadata={
                            "name": "customerValue",
                            "type": "Element",
                        },
                    )
                    type_value: str | None = field(
                        default=None,
                        metadata={
                            "name": "type",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )

    @dataclass(kw_only=True)
    class FareFamilies:
        family_information: FareMasterPricerTravelBoardSearch.FareFamilies.FamilyInformation = field(
            metadata={
                "name": "familyInformation",
                "type": "Element",
            }
        )
        family_criteria: (
            FareMasterPricerTravelBoardSearch.FareFamilies.FamilyCriteria
            | None
        ) = field(
            default=None,
            metadata={
                "name": "familyCriteria",
                "type": "Element",
            },
        )
        fare_family_segment: list[
            FareMasterPricerTravelBoardSearch.FareFamilies.FareFamilySegment
        ] = field(
            default_factory=list,
            metadata={
                "name": "fareFamilySegment",
                "type": "Element",
                "max_occurs": 6,
            },
        )
        other_possible_criteria: list[
            FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria
        ] = field(
            default_factory=list,
            metadata={
                "name": "otherPossibleCriteria",
                "type": "Element",
                "max_occurs": 20,
            },
        )

        @dataclass(kw_only=True)
        class FamilyInformation:
            ref_number: Decimal | None = field(
                default=None,
                metadata={
                    "name": "refNumber",
                    "type": "Element",
                },
            )
            fare_familyname: str | None = field(
                default=None,
                metadata={
                    "name": "fareFamilyname",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 10,
                },
            )
            hierarchy: Decimal | None = field(
                default=None,
                metadata={
                    "type": "Element",
                },
            )
            commercial_family_details: list[
                FareMasterPricerTravelBoardSearch.FareFamilies.FamilyInformation.CommercialFamilyDetails
            ] = field(
                default_factory=list,
                metadata={
                    "name": "commercialFamilyDetails",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )

            @dataclass(kw_only=True)
            class CommercialFamilyDetails:
                commercial_family: str = field(
                    metadata={
                        "name": "commercialFamily",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 10,
                    }
                )

        @dataclass(kw_only=True)
        class FamilyCriteria:
            carrier_id: list[str] = field(
                default_factory=list,
                metadata={
                    "name": "carrierId",
                    "type": "Element",
                    "max_occurs": 20,
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            rdb: list[str] = field(
                default_factory=list,
                metadata={
                    "type": "Element",
                    "max_occurs": 20,
                    "min_length": 1,
                    "max_length": 2,
                },
            )
            fare_family_info: (
                FareMasterPricerTravelBoardSearch.FareFamilies.FamilyCriteria.FareFamilyInfo
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "fareFamilyInfo",
                    "type": "Element",
                },
            )
            fare_product_detail: list[
                FareMasterPricerTravelBoardSearch.FareFamilies.FamilyCriteria.FareProductDetail
            ] = field(
                default_factory=list,
                metadata={
                    "name": "fareProductDetail",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )
            corporate_info: list[
                FareMasterPricerTravelBoardSearch.FareFamilies.FamilyCriteria.CorporateInfo
            ] = field(
                default_factory=list,
                metadata={
                    "name": "corporateInfo",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )
            cabin_product: list[
                FareMasterPricerTravelBoardSearch.FareFamilies.FamilyCriteria.CabinProduct
            ] = field(
                default_factory=list,
                metadata={
                    "name": "cabinProduct",
                    "type": "Element",
                    "max_occurs": 6,
                },
            )
            cabin_processing_identifier: str | None = field(
                default=None,
                metadata={
                    "name": "cabinProcessingIdentifier",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            date_time_details: list[
                FareMasterPricerTravelBoardSearch.FareFamilies.FamilyCriteria.DateTimeDetails
            ] = field(
                default_factory=list,
                metadata={
                    "name": "dateTimeDetails",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )
            other_criteria: list[
                FareMasterPricerTravelBoardSearch.FareFamilies.FamilyCriteria.OtherCriteria
            ] = field(
                default_factory=list,
                metadata={
                    "name": "otherCriteria",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )

            @dataclass(kw_only=True)
            class FareFamilyInfo:
                fare_family_qual: list[str] = field(
                    default_factory=list,
                    metadata={
                        "name": "fareFamilyQual",
                        "type": "Element",
                        "min_occurs": 1,
                        "max_occurs": 9,
                        "min_length": 0,
                        "max_length": 3,
                    },
                )

            @dataclass(kw_only=True)
            class FareProductDetail:
                fare_basis: str | None = field(
                    default=None,
                    metadata={
                        "name": "fareBasis",
                        "type": "Element",
                        "min_length": 0,
                        "max_length": 18,
                    },
                )
                fare_type: list[str] = field(
                    default_factory=list,
                    metadata={
                        "name": "fareType",
                        "type": "Element",
                        "max_occurs": 3,
                        "min_length": 0,
                        "max_length": 3,
                    },
                )

            @dataclass(kw_only=True)
            class CorporateInfo:
                corporate_number_identifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "corporateNumberIdentifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 12,
                    },
                )
                corporate_name: str | None = field(
                    default=None,
                    metadata={
                        "name": "corporateName",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 20,
                    },
                )

            @dataclass(kw_only=True)
            class CabinProduct:
                cabin_designator: str = field(
                    metadata={
                        "name": "cabinDesignator",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 1,
                    }
                )

            @dataclass(kw_only=True)
            class DateTimeDetails:
                date: str = field(
                    metadata={
                        "type": "Element",
                        "min_length": 6,
                        "max_length": 6,
                    }
                )
                other_date: Decimal | None = field(
                    default=None,
                    metadata={
                        "name": "otherDate",
                        "type": "Element",
                    },
                )

            @dataclass(kw_only=True)
            class OtherCriteria:
                name: str = field(
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 5,
                    }
                )
                value: list[str] = field(
                    default_factory=list,
                    metadata={
                        "type": "Element",
                        "max_occurs": 10,
                        "min_length": 1,
                        "max_length": 20,
                    },
                )

        @dataclass(kw_only=True)
        class FareFamilySegment:
            reference_info: FareMasterPricerTravelBoardSearch.FareFamilies.FareFamilySegment.ReferenceInfo = field(
                metadata={
                    "name": "referenceInfo",
                    "type": "Element",
                }
            )
            family_criteria: (
                FareMasterPricerTravelBoardSearch.FareFamilies.FareFamilySegment.FamilyCriteria
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "familyCriteria",
                    "type": "Element",
                },
            )

            @dataclass(kw_only=True)
            class ReferenceInfo:
                referencing_detail: list[
                    FareMasterPricerTravelBoardSearch.FareFamilies.FareFamilySegment.ReferenceInfo.ReferencingDetail
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "referencingDetail",
                        "type": "Element",
                        "max_occurs": 9,
                    },
                )

                @dataclass(kw_only=True)
                class ReferencingDetail:
                    ref_qualifier: str | None = field(
                        default=None,
                        metadata={
                            "name": "refQualifier",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )
                    ref_number: Decimal = field(
                        metadata={
                            "name": "refNumber",
                            "type": "Element",
                        }
                    )

            @dataclass(kw_only=True)
            class FamilyCriteria:
                carrier_id: list[str] = field(
                    default_factory=list,
                    metadata={
                        "name": "carrierId",
                        "type": "Element",
                        "max_occurs": 20,
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                rdb: list[str] = field(
                    default_factory=list,
                    metadata={
                        "type": "Element",
                        "max_occurs": 20,
                        "min_length": 1,
                        "max_length": 2,
                    },
                )
                fare_family_info: (
                    FareMasterPricerTravelBoardSearch.FareFamilies.FareFamilySegment.FamilyCriteria.FareFamilyInfo
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "fareFamilyInfo",
                        "type": "Element",
                    },
                )
                fare_product_detail: list[
                    FareMasterPricerTravelBoardSearch.FareFamilies.FareFamilySegment.FamilyCriteria.FareProductDetail
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "fareProductDetail",
                        "type": "Element",
                        "max_occurs": 20,
                    },
                )
                corporate_info: list[
                    FareMasterPricerTravelBoardSearch.FareFamilies.FareFamilySegment.FamilyCriteria.CorporateInfo
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "corporateInfo",
                        "type": "Element",
                        "max_occurs": 20,
                    },
                )
                cabin_product: list[
                    FareMasterPricerTravelBoardSearch.FareFamilies.FareFamilySegment.FamilyCriteria.CabinProduct
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "cabinProduct",
                        "type": "Element",
                        "max_occurs": 6,
                    },
                )
                cabin_processing_identifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "cabinProcessingIdentifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                date_time_details: list[
                    FareMasterPricerTravelBoardSearch.FareFamilies.FareFamilySegment.FamilyCriteria.DateTimeDetails
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "dateTimeDetails",
                        "type": "Element",
                        "max_occurs": 20,
                    },
                )
                other_criteria: list[
                    FareMasterPricerTravelBoardSearch.FareFamilies.FareFamilySegment.FamilyCriteria.OtherCriteria
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "otherCriteria",
                        "type": "Element",
                        "max_occurs": 20,
                    },
                )

                @dataclass(kw_only=True)
                class FareFamilyInfo:
                    fare_family_qual: list[str] = field(
                        default_factory=list,
                        metadata={
                            "name": "fareFamilyQual",
                            "type": "Element",
                            "min_occurs": 1,
                            "max_occurs": 9,
                            "min_length": 0,
                            "max_length": 3,
                        },
                    )

                @dataclass(kw_only=True)
                class FareProductDetail:
                    fare_basis: str | None = field(
                        default=None,
                        metadata={
                            "name": "fareBasis",
                            "type": "Element",
                            "min_length": 0,
                            "max_length": 18,
                        },
                    )
                    fare_type: list[str] = field(
                        default_factory=list,
                        metadata={
                            "name": "fareType",
                            "type": "Element",
                            "max_occurs": 3,
                            "min_length": 0,
                            "max_length": 3,
                        },
                    )

                @dataclass(kw_only=True)
                class CorporateInfo:
                    corporate_number_identifier: str | None = field(
                        default=None,
                        metadata={
                            "name": "corporateNumberIdentifier",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 12,
                        },
                    )
                    corporate_name: str | None = field(
                        default=None,
                        metadata={
                            "name": "corporateName",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 20,
                        },
                    )

                @dataclass(kw_only=True)
                class CabinProduct:
                    cabin_designator: str = field(
                        metadata={
                            "name": "cabinDesignator",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 1,
                        }
                    )

                @dataclass(kw_only=True)
                class DateTimeDetails:
                    date: str = field(
                        metadata={
                            "type": "Element",
                            "min_length": 6,
                            "max_length": 6,
                        }
                    )
                    other_date: Decimal | None = field(
                        default=None,
                        metadata={
                            "name": "otherDate",
                            "type": "Element",
                        },
                    )

                @dataclass(kw_only=True)
                class OtherCriteria:
                    name: str = field(
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 5,
                        }
                    )
                    value: list[str] = field(
                        default_factory=list,
                        metadata={
                            "type": "Element",
                            "max_occurs": 10,
                            "min_length": 1,
                            "max_length": 20,
                        },
                    )

        @dataclass(kw_only=True)
        class OtherPossibleCriteria:
            logical_link: FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.LogicalLink = field(
                metadata={
                    "name": "logicalLink",
                    "type": "Element",
                }
            )
            family_criteria: (
                FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FamilyCriteria
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "familyCriteria",
                    "type": "Element",
                },
            )
            fare_family_segment: list[
                FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FareFamilySegment
            ] = field(
                default_factory=list,
                metadata={
                    "name": "fareFamilySegment",
                    "type": "Element",
                    "max_occurs": 6,
                },
            )

            @dataclass(kw_only=True)
            class LogicalLink:
                boolean_expression: FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.LogicalLink.BooleanExpression = field(
                    metadata={
                        "name": "booleanExpression",
                        "type": "Element",
                    }
                )

                @dataclass(kw_only=True)
                class BooleanExpression:
                    code_operator: str | None = field(
                        default=None,
                        metadata={
                            "name": "codeOperator",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )

            @dataclass(kw_only=True)
            class FamilyCriteria:
                carrier_id: list[str] = field(
                    default_factory=list,
                    metadata={
                        "name": "carrierId",
                        "type": "Element",
                        "max_occurs": 20,
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                rdb: list[str] = field(
                    default_factory=list,
                    metadata={
                        "type": "Element",
                        "max_occurs": 20,
                        "min_length": 1,
                        "max_length": 2,
                    },
                )
                fare_family_info: (
                    FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FamilyCriteria.FareFamilyInfo
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "fareFamilyInfo",
                        "type": "Element",
                    },
                )
                fare_product_detail: list[
                    FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FamilyCriteria.FareProductDetail
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "fareProductDetail",
                        "type": "Element",
                        "max_occurs": 20,
                    },
                )
                corporate_info: list[
                    FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FamilyCriteria.CorporateInfo
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "corporateInfo",
                        "type": "Element",
                        "max_occurs": 20,
                    },
                )
                cabin_product: list[
                    FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FamilyCriteria.CabinProduct
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "cabinProduct",
                        "type": "Element",
                        "max_occurs": 6,
                    },
                )
                cabin_processing_identifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "cabinProcessingIdentifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                date_time_details: list[
                    FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FamilyCriteria.DateTimeDetails
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "dateTimeDetails",
                        "type": "Element",
                        "max_occurs": 20,
                    },
                )
                other_criteria: list[
                    FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FamilyCriteria.OtherCriteria
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "otherCriteria",
                        "type": "Element",
                        "max_occurs": 20,
                    },
                )

                @dataclass(kw_only=True)
                class FareFamilyInfo:
                    fare_family_qual: list[str] = field(
                        default_factory=list,
                        metadata={
                            "name": "fareFamilyQual",
                            "type": "Element",
                            "min_occurs": 1,
                            "max_occurs": 9,
                            "min_length": 0,
                            "max_length": 3,
                        },
                    )

                @dataclass(kw_only=True)
                class FareProductDetail:
                    fare_basis: str | None = field(
                        default=None,
                        metadata={
                            "name": "fareBasis",
                            "type": "Element",
                            "min_length": 0,
                            "max_length": 18,
                        },
                    )
                    fare_type: list[str] = field(
                        default_factory=list,
                        metadata={
                            "name": "fareType",
                            "type": "Element",
                            "max_occurs": 3,
                            "min_length": 0,
                            "max_length": 3,
                        },
                    )

                @dataclass(kw_only=True)
                class CorporateInfo:
                    corporate_number_identifier: str | None = field(
                        default=None,
                        metadata={
                            "name": "corporateNumberIdentifier",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 12,
                        },
                    )
                    corporate_name: str | None = field(
                        default=None,
                        metadata={
                            "name": "corporateName",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 20,
                        },
                    )

                @dataclass(kw_only=True)
                class CabinProduct:
                    cabin_designator: str = field(
                        metadata={
                            "name": "cabinDesignator",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 1,
                        }
                    )

                @dataclass(kw_only=True)
                class DateTimeDetails:
                    date: str = field(
                        metadata={
                            "type": "Element",
                            "min_length": 6,
                            "max_length": 6,
                        }
                    )
                    other_date: Decimal | None = field(
                        default=None,
                        metadata={
                            "name": "otherDate",
                            "type": "Element",
                        },
                    )

                @dataclass(kw_only=True)
                class OtherCriteria:
                    name: str = field(
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 5,
                        }
                    )
                    value: list[str] = field(
                        default_factory=list,
                        metadata={
                            "type": "Element",
                            "max_occurs": 10,
                            "min_length": 1,
                            "max_length": 20,
                        },
                    )

            @dataclass(kw_only=True)
            class FareFamilySegment:
                reference_info: FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FareFamilySegment.ReferenceInfo = field(
                    metadata={
                        "name": "referenceInfo",
                        "type": "Element",
                    }
                )
                family_criteria: (
                    FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FareFamilySegment.FamilyCriteria
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "familyCriteria",
                        "type": "Element",
                    },
                )

                @dataclass(kw_only=True)
                class ReferenceInfo:
                    referencing_detail: list[
                        FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FareFamilySegment.ReferenceInfo.ReferencingDetail
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "referencingDetail",
                            "type": "Element",
                            "max_occurs": 9,
                        },
                    )

                    @dataclass(kw_only=True)
                    class ReferencingDetail:
                        ref_qualifier: str | None = field(
                            default=None,
                            metadata={
                                "name": "refQualifier",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        ref_number: Decimal = field(
                            metadata={
                                "name": "refNumber",
                                "type": "Element",
                            }
                        )

                @dataclass(kw_only=True)
                class FamilyCriteria:
                    carrier_id: list[str] = field(
                        default_factory=list,
                        metadata={
                            "name": "carrierId",
                            "type": "Element",
                            "max_occurs": 20,
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )
                    rdb: list[str] = field(
                        default_factory=list,
                        metadata={
                            "type": "Element",
                            "max_occurs": 20,
                            "min_length": 1,
                            "max_length": 2,
                        },
                    )
                    fare_family_info: (
                        FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FareFamilySegment.FamilyCriteria.FareFamilyInfo
                        | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "fareFamilyInfo",
                            "type": "Element",
                        },
                    )
                    fare_product_detail: list[
                        FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FareFamilySegment.FamilyCriteria.FareProductDetail
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "fareProductDetail",
                            "type": "Element",
                            "max_occurs": 20,
                        },
                    )
                    corporate_info: list[
                        FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FareFamilySegment.FamilyCriteria.CorporateInfo
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "corporateInfo",
                            "type": "Element",
                            "max_occurs": 20,
                        },
                    )
                    cabin_product: list[
                        FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FareFamilySegment.FamilyCriteria.CabinProduct
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "cabinProduct",
                            "type": "Element",
                            "max_occurs": 6,
                        },
                    )
                    cabin_processing_identifier: str | None = field(
                        default=None,
                        metadata={
                            "name": "cabinProcessingIdentifier",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )
                    date_time_details: list[
                        FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FareFamilySegment.FamilyCriteria.DateTimeDetails
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "dateTimeDetails",
                            "type": "Element",
                            "max_occurs": 20,
                        },
                    )
                    other_criteria: list[
                        FareMasterPricerTravelBoardSearch.FareFamilies.OtherPossibleCriteria.FareFamilySegment.FamilyCriteria.OtherCriteria
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "otherCriteria",
                            "type": "Element",
                            "max_occurs": 20,
                        },
                    )

                    @dataclass(kw_only=True)
                    class FareFamilyInfo:
                        fare_family_qual: list[str] = field(
                            default_factory=list,
                            metadata={
                                "name": "fareFamilyQual",
                                "type": "Element",
                                "min_occurs": 1,
                                "max_occurs": 9,
                                "min_length": 0,
                                "max_length": 3,
                            },
                        )

                    @dataclass(kw_only=True)
                    class FareProductDetail:
                        fare_basis: str | None = field(
                            default=None,
                            metadata={
                                "name": "fareBasis",
                                "type": "Element",
                                "min_length": 0,
                                "max_length": 18,
                            },
                        )
                        fare_type: list[str] = field(
                            default_factory=list,
                            metadata={
                                "name": "fareType",
                                "type": "Element",
                                "max_occurs": 3,
                                "min_length": 0,
                                "max_length": 3,
                            },
                        )

                    @dataclass(kw_only=True)
                    class CorporateInfo:
                        corporate_number_identifier: str | None = field(
                            default=None,
                            metadata={
                                "name": "corporateNumberIdentifier",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 12,
                            },
                        )
                        corporate_name: str | None = field(
                            default=None,
                            metadata={
                                "name": "corporateName",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 20,
                            },
                        )

                    @dataclass(kw_only=True)
                    class CabinProduct:
                        cabin_designator: str = field(
                            metadata={
                                "name": "cabinDesignator",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 1,
                            }
                        )

                    @dataclass(kw_only=True)
                    class DateTimeDetails:
                        date: str = field(
                            metadata={
                                "type": "Element",
                                "min_length": 6,
                                "max_length": 6,
                            }
                        )
                        other_date: Decimal | None = field(
                            default=None,
                            metadata={
                                "name": "otherDate",
                                "type": "Element",
                            },
                        )

                    @dataclass(kw_only=True)
                    class OtherCriteria:
                        name: str = field(
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 5,
                            }
                        )
                        value: list[str] = field(
                            default_factory=list,
                            metadata={
                                "type": "Element",
                                "max_occurs": 10,
                                "min_length": 1,
                                "max_length": 20,
                            },
                        )

    @dataclass(kw_only=True)
    class FareOptions:
        pricing_tick_info: FareMasterPricerTravelBoardSearch.FareOptions.PricingTickInfo = field(
            metadata={
                "name": "pricingTickInfo",
                "type": "Element",
            }
        )
        corporate: (
            FareMasterPricerTravelBoardSearch.FareOptions.Corporate | None
        ) = field(
            default=None,
            metadata={
                "type": "Element",
            },
        )
        ticketing_price_scheme: (
            FareMasterPricerTravelBoardSearch.FareOptions.TicketingPriceScheme
            | None
        ) = field(
            default=None,
            metadata={
                "name": "ticketingPriceScheme",
                "type": "Element",
            },
        )
        fee_id_description: (
            FareMasterPricerTravelBoardSearch.FareOptions.FeeIdDescription
            | None
        ) = field(
            default=None,
            metadata={
                "name": "feeIdDescription",
                "type": "Element",
            },
        )
        conversion_rate: (
            FareMasterPricerTravelBoardSearch.FareOptions.ConversionRate | None
        ) = field(
            default=None,
            metadata={
                "name": "conversionRate",
                "type": "Element",
            },
        )
        form_of_payment: (
            FareMasterPricerTravelBoardSearch.FareOptions.FormOfPayment | None
        ) = field(
            default=None,
            metadata={
                "name": "formOfPayment",
                "type": "Element",
            },
        )
        frequent_traveller_info: (
            FareMasterPricerTravelBoardSearch.FareOptions.FrequentTravellerInfo
            | None
        ) = field(
            default=None,
            metadata={
                "name": "frequentTravellerInfo",
                "type": "Element",
            },
        )
        monetary_cabin_info: (
            FareMasterPricerTravelBoardSearch.FareOptions.MonetaryCabinInfo
            | None
        ) = field(
            default=None,
            metadata={
                "name": "monetaryCabinInfo",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class PricingTickInfo:
            pricing_ticketing: (
                FareMasterPricerTravelBoardSearch.FareOptions.PricingTickInfo.PricingTicketing
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "pricingTicketing",
                    "type": "Element",
                },
            )
            ticketing_date: (
                FareMasterPricerTravelBoardSearch.FareOptions.PricingTickInfo.TicketingDate
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "ticketingDate",
                    "type": "Element",
                },
            )
            company_id: object | None = field(
                default=None,
                metadata={
                    "name": "companyId",
                    "type": "Element",
                },
            )
            selling_point: (
                FareMasterPricerTravelBoardSearch.FareOptions.PricingTickInfo.SellingPoint
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "sellingPoint",
                    "type": "Element",
                },
            )
            ticketing_point: (
                FareMasterPricerTravelBoardSearch.FareOptions.PricingTickInfo.TicketingPoint
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "ticketingPoint",
                    "type": "Element",
                },
            )
            journey_origin_point: (
                FareMasterPricerTravelBoardSearch.FareOptions.PricingTickInfo.JourneyOriginPoint
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "journeyOriginPoint",
                    "type": "Element",
                },
            )
            corporate_id: (
                FareMasterPricerTravelBoardSearch.FareOptions.PricingTickInfo.CorporateId
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "corporateId",
                    "type": "Element",
                },
            )

            @dataclass(kw_only=True)
            class PricingTicketing:
                price_type: list[str] = field(
                    default_factory=list,
                    metadata={
                        "name": "priceType",
                        "type": "Element",
                        "min_occurs": 1,
                        "max_occurs": 50,
                        "min_length": 0,
                        "max_length": 3,
                    },
                )

            @dataclass(kw_only=True)
            class TicketingDate:
                date: str = field(
                    metadata={
                        "type": "Element",
                        "min_length": 6,
                        "max_length": 6,
                    }
                )
                rtc_date: str | None = field(
                    default=None,
                    metadata={
                        "name": "rtcDate",
                        "type": "Element",
                        "min_length": 6,
                        "max_length": 6,
                    },
                )

            @dataclass(kw_only=True)
            class SellingPoint:
                location_id: str = field(
                    metadata={
                        "name": "locationId",
                        "type": "Element",
                        "min_length": 3,
                        "max_length": 5,
                    }
                )
                country: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )

            @dataclass(kw_only=True)
            class TicketingPoint:
                location_id: str = field(
                    metadata={
                        "name": "locationId",
                        "type": "Element",
                        "min_length": 3,
                        "max_length": 5,
                    }
                )
                country: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )

            @dataclass(kw_only=True)
            class JourneyOriginPoint:
                location_id: str = field(
                    metadata={
                        "name": "locationId",
                        "type": "Element",
                        "min_length": 3,
                        "max_length": 5,
                    }
                )
                country: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )

            @dataclass(kw_only=True)
            class CorporateId:
                arc_number: str | None = field(
                    default=None,
                    metadata={
                        "name": "arcNumber",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 12,
                    },
                )
                ersp_number: str | None = field(
                    default=None,
                    metadata={
                        "name": "erspNumber",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 12,
                    },
                )
                iata_number: str | None = field(
                    default=None,
                    metadata={
                        "name": "iataNumber",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 12,
                    },
                )

        @dataclass(kw_only=True)
        class Corporate:
            corporate_id: list[
                FareMasterPricerTravelBoardSearch.FareOptions.Corporate.CorporateId
            ] = field(
                default_factory=list,
                metadata={
                    "name": "corporateId",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )

            @dataclass(kw_only=True)
            class CorporateId:
                corporate_qualifier: str = field(
                    metadata={
                        "name": "corporateQualifier",
                        "type": "Element",
                        "min_length": 0,
                        "max_length": 3,
                    }
                )
                identity: list[str] = field(
                    default_factory=list,
                    metadata={
                        "type": "Element",
                        "min_occurs": 1,
                        "max_occurs": 9,
                        "min_length": 1,
                        "max_length": 20,
                    },
                )

        @dataclass(kw_only=True)
        class TicketingPriceScheme:
            reference_number: str = field(
                metadata={
                    "name": "referenceNumber",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 35,
                }
            )
            name: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 35,
                },
            )
            status: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            description: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 250,
                },
            )

        @dataclass(kw_only=True)
        class FeeIdDescription:
            fee_id: list[
                FareMasterPricerTravelBoardSearch.FareOptions.FeeIdDescription.FeeId
            ] = field(
                default_factory=list,
                metadata={
                    "name": "feeId",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )

            @dataclass(kw_only=True)
            class FeeId:
                fee_type: str = field(
                    metadata={
                        "name": "feeType",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 5,
                    }
                )
                fee_id_number: str = field(
                    metadata={
                        "name": "feeIdNumber",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 50,
                    }
                )

        @dataclass(kw_only=True)
        class ConversionRate:
            conversion_rate_detail: list[
                FareMasterPricerTravelBoardSearch.FareOptions.ConversionRate.ConversionRateDetail
            ] = field(
                default_factory=list,
                metadata={
                    "name": "conversionRateDetail",
                    "type": "Element",
                    "min_occurs": 1,
                    "max_occurs": 2,
                },
            )

            @dataclass(kw_only=True)
            class ConversionRateDetail:
                conversion_type: str | None = field(
                    default=None,
                    metadata={
                        "name": "conversionType",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                currency: str = field(
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    }
                )

        @dataclass(kw_only=True)
        class FormOfPayment:
            form_of_payment_details: list[
                FareMasterPricerTravelBoardSearch.FareOptions.FormOfPayment.FormOfPaymentDetails
            ] = field(
                default_factory=list,
                metadata={
                    "name": "formOfPaymentDetails",
                    "type": "Element",
                    "max_occurs": 9,
                },
            )

            @dataclass(kw_only=True)
            class FormOfPaymentDetails:
                type_value: str = field(
                    metadata={
                        "name": "type",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    }
                )
                charged_amount: Decimal | None = field(
                    default=None,
                    metadata={
                        "name": "chargedAmount",
                        "type": "Element",
                    },
                )
                credit_card_number: str | None = field(
                    default=None,
                    metadata={
                        "name": "creditCardNumber",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 20,
                    },
                )

        @dataclass(kw_only=True)
        class FrequentTravellerInfo:
            frequent_traveller_details: list[
                FareMasterPricerTravelBoardSearch.FareOptions.FrequentTravellerInfo.FrequentTravellerDetails
            ] = field(
                default_factory=list,
                metadata={
                    "name": "frequentTravellerDetails",
                    "type": "Element",
                    "min_occurs": 1,
                    "max_occurs": 99,
                },
            )

            @dataclass(kw_only=True)
            class FrequentTravellerDetails:
                carrier: str = field(
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    }
                )
                number: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 25,
                    },
                )
                customer_reference: str | None = field(
                    default=None,
                    metadata={
                        "name": "customerReference",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 10,
                    },
                )
                tier_level: str | None = field(
                    default=None,
                    metadata={
                        "name": "tierLevel",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 35,
                    },
                )
                priority_code: str | None = field(
                    default=None,
                    metadata={
                        "name": "priorityCode",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 12,
                    },
                )
                tier_description: str | None = field(
                    default=None,
                    metadata={
                        "name": "tierDescription",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 35,
                    },
                )
                type_value: str | None = field(
                    default=None,
                    metadata={
                        "name": "type",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )

        @dataclass(kw_only=True)
        class MonetaryCabinInfo:
            money_and_cabin_info: list[
                FareMasterPricerTravelBoardSearch.FareOptions.MonetaryCabinInfo.MoneyAndCabinInfo
            ] = field(
                default_factory=list,
                metadata={
                    "name": "moneyAndCabinInfo",
                    "type": "Element",
                    "max_occurs": 99,
                },
            )

            @dataclass(kw_only=True)
            class MoneyAndCabinInfo:
                amount_type: str | None = field(
                    default=None,
                    metadata={
                        "name": "amountType",
                        "type": "Element",
                        "min_length": 0,
                        "max_length": 3,
                    },
                )
                amount: Decimal = field(
                    metadata={
                        "type": "Element",
                    }
                )
                currency: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                location_id: str | None = field(
                    default=None,
                    metadata={
                        "name": "locationId",
                        "type": "Element",
                        "min_length": 3,
                        "max_length": 5,
                    },
                )
                cabin_class_designator: list[str] = field(
                    default_factory=list,
                    metadata={
                        "name": "cabinClassDesignator",
                        "type": "Element",
                        "max_occurs": 9,
                        "min_length": 1,
                        "max_length": 1,
                    },
                )

    @dataclass(kw_only=True)
    class PriceToBeat:
        money_info: FareMasterPricerTravelBoardSearch.PriceToBeat.MoneyInfo = (
            field(
                metadata={
                    "name": "moneyInfo",
                    "type": "Element",
                }
            )
        )
        additional_money_info: list[
            FareMasterPricerTravelBoardSearch.PriceToBeat.AdditionalMoneyInfo
        ] = field(
            default_factory=list,
            metadata={
                "name": "additionalMoneyInfo",
                "type": "Element",
                "max_occurs": 19,
            },
        )

        @dataclass(kw_only=True)
        class MoneyInfo:
            qualifier: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            amount: Decimal = field(
                metadata={
                    "type": "Element",
                }
            )
            currency: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )

        @dataclass(kw_only=True)
        class AdditionalMoneyInfo:
            qualifier: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            amount: Decimal = field(
                metadata={
                    "type": "Element",
                }
            )
            currency: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            location_id: str | None = field(
                default=None,
                metadata={
                    "name": "locationId",
                    "type": "Element",
                    "min_length": 3,
                    "max_length": 3,
                },
            )

    @dataclass(kw_only=True)
    class TaxInfo:
        withhold_tax_surcharge: str | None = field(
            default=None,
            metadata={
                "name": "withholdTaxSurcharge",
                "type": "Element",
                "min_length": 1,
                "max_length": 3,
            },
        )
        tax_detail: list[
            FareMasterPricerTravelBoardSearch.TaxInfo.TaxDetail
        ] = field(
            default_factory=list,
            metadata={
                "name": "taxDetail",
                "type": "Element",
                "max_occurs": 99,
            },
        )

        @dataclass(kw_only=True)
        class TaxDetail:
            rate: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 18,
                },
            )
            country: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            currency: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            type_value: str | None = field(
                default=None,
                metadata={
                    "name": "type",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            amount_qualifier: str | None = field(
                default=None,
                metadata={
                    "name": "amountQualifier",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )

    @dataclass(kw_only=True)
    class TravelFlightInfo:
        cabin_id: (
            FareMasterPricerTravelBoardSearch.TravelFlightInfo.CabinId | None
        ) = field(
            default=None,
            metadata={
                "name": "cabinId",
                "type": "Element",
            },
        )
        company_identity: list[
            FareMasterPricerTravelBoardSearch.TravelFlightInfo.CompanyIdentity
        ] = field(
            default_factory=list,
            metadata={
                "name": "companyIdentity",
                "type": "Element",
                "max_occurs": 20,
            },
        )
        flight_detail: (
            FareMasterPricerTravelBoardSearch.TravelFlightInfo.FlightDetail
            | None
        ) = field(
            default=None,
            metadata={
                "name": "flightDetail",
                "type": "Element",
            },
        )
        inclusion_detail: list[
            FareMasterPricerTravelBoardSearch.TravelFlightInfo.InclusionDetail
        ] = field(
            default_factory=list,
            metadata={
                "name": "inclusionDetail",
                "type": "Element",
                "max_occurs": 20,
            },
        )
        exclusion_detail: list[
            FareMasterPricerTravelBoardSearch.TravelFlightInfo.ExclusionDetail
        ] = field(
            default_factory=list,
            metadata={
                "name": "exclusionDetail",
                "type": "Element",
                "max_occurs": 20,
            },
        )
        unit_number_detail: list[
            FareMasterPricerTravelBoardSearch.TravelFlightInfo.UnitNumberDetail
        ] = field(
            default_factory=list,
            metadata={
                "name": "unitNumberDetail",
                "type": "Element",
                "max_occurs": 20,
            },
        )

        @dataclass(kw_only=True)
        class CabinId:
            cabin_qualifier: str | None = field(
                default=None,
                metadata={
                    "name": "cabinQualifier",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 2,
                },
            )
            cabin: list[str] = field(
                default_factory=list,
                metadata={
                    "type": "Element",
                    "max_occurs": 5,
                    "min_length": 0,
                    "max_length": 1,
                },
            )

        @dataclass(kw_only=True)
        class CompanyIdentity:
            carrier_qualifier: str = field(
                metadata={
                    "name": "carrierQualifier",
                    "type": "Element",
                    "min_length": 0,
                    "max_length": 1,
                }
            )
            carrier_id: list[str] = field(
                default_factory=list,
                metadata={
                    "name": "carrierId",
                    "type": "Element",
                    "min_occurs": 1,
                    "max_occurs": 999,
                    "min_length": 2,
                    "max_length": 3,
                },
            )

        @dataclass(kw_only=True)
        class FlightDetail:
            flight_type: list[str] = field(
                default_factory=list,
                metadata={
                    "name": "flightType",
                    "type": "Element",
                    "max_occurs": 9,
                    "min_length": 1,
                    "max_length": 2,
                },
            )

        @dataclass(kw_only=True)
        class InclusionDetail:
            inclusion_identifier: str = field(
                metadata={
                    "name": "inclusionIdentifier",
                    "type": "Element",
                    "min_length": 0,
                    "max_length": 1,
                }
            )
            location_id: str = field(
                metadata={
                    "name": "locationId",
                    "type": "Element",
                    "min_length": 3,
                    "max_length": 5,
                }
            )
            airport_city_qualifier: str | None = field(
                default=None,
                metadata={
                    "name": "airportCityQualifier",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 1,
                },
            )

        @dataclass(kw_only=True)
        class ExclusionDetail:
            exclusion_identifier: str = field(
                metadata={
                    "name": "exclusionIdentifier",
                    "type": "Element",
                    "min_length": 0,
                    "max_length": 1,
                }
            )
            location_id: str = field(
                metadata={
                    "name": "locationId",
                    "type": "Element",
                    "min_length": 3,
                    "max_length": 5,
                }
            )
            airport_city_qualifier: str | None = field(
                default=None,
                metadata={
                    "name": "airportCityQualifier",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 1,
                },
            )

        @dataclass(kw_only=True)
        class UnitNumberDetail:
            number_of_units: Decimal = field(
                metadata={
                    "name": "numberOfUnits",
                    "type": "Element",
                }
            )
            type_of_unit: str = field(
                metadata={
                    "name": "typeOfUnit",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                }
            )

    @dataclass(kw_only=True)
    class ValueSearch:
        criteria_name: str | None = field(
            default=None,
            metadata={
                "name": "criteriaName",
                "type": "Element",
                "min_length": 1,
                "max_length": 50,
            },
        )
        criteria_code: str | None = field(
            default=None,
            metadata={
                "name": "criteriaCode",
                "type": "Element",
                "min_length": 1,
                "max_length": 3,
            },
        )
        value: str | None = field(
            default=None,
            metadata={
                "type": "Element",
                "min_length": 1,
                "max_length": 18,
            },
        )
        criteria_details: list[
            FareMasterPricerTravelBoardSearch.ValueSearch.CriteriaDetails
        ] = field(
            default_factory=list,
            metadata={
                "name": "criteriaDetails",
                "type": "Element",
                "max_occurs": 10,
            },
        )

        @dataclass(kw_only=True)
        class CriteriaDetails:
            type_value: str | None = field(
                default=None,
                metadata={
                    "name": "type",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            value: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 18,
                },
            )
            attribute: list[str] = field(
                default_factory=list,
                metadata={
                    "type": "Element",
                    "max_occurs": 99,
                    "min_length": 1,
                    "max_length": 9,
                },
            )

    @dataclass(kw_only=True)
    class Buckets:
        bucket_info: FareMasterPricerTravelBoardSearch.Buckets.BucketInfo = (
            field(
                metadata={
                    "name": "bucketInfo",
                    "type": "Element",
                }
            )
        )
        bucket_details: list[
            FareMasterPricerTravelBoardSearch.Buckets.BucketDetails
        ] = field(
            default_factory=list,
            metadata={
                "name": "bucketDetails",
                "type": "Element",
                "max_occurs": 15,
            },
        )

        @dataclass(kw_only=True)
        class BucketInfo:
            number: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            name: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 20,
                },
            )
            completion: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            mode: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            value_ref: str | None = field(
                default=None,
                metadata={
                    "name": "valueRef",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            weight: Decimal | None = field(
                default=None,
                metadata={
                    "type": "Element",
                },
            )
            count: Decimal | None = field(
                default=None,
                metadata={
                    "type": "Element",
                },
            )
            attribute_count: Decimal | None = field(
                default=None,
                metadata={
                    "name": "attributeCount",
                    "type": "Element",
                },
            )

        @dataclass(kw_only=True)
        class BucketDetails:
            code: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            type_value: str | None = field(
                default=None,
                metadata={
                    "name": "type",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            attribute: list[
                FareMasterPricerTravelBoardSearch.Buckets.BucketDetails.Attribute
            ] = field(
                default_factory=list,
                metadata={
                    "type": "Element",
                    "max_occurs": 10,
                },
            )

            @dataclass(kw_only=True)
            class Attribute:
                requested_sgt: str | None = field(
                    default=None,
                    metadata={
                        "name": "requestedSgt",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                value: list[str] = field(
                    default_factory=list,
                    metadata={
                        "type": "Element",
                        "max_occurs": 50,
                        "min_length": 1,
                        "max_length": 20,
                    },
                )

    @dataclass(kw_only=True)
    class Itinerary:
        requested_segment_ref: FareMasterPricerTravelBoardSearch.Itinerary.RequestedSegmentRef = field(
            metadata={
                "name": "requestedSegmentRef",
                "type": "Element",
            }
        )
        departure_localization: (
            FareMasterPricerTravelBoardSearch.Itinerary.DepartureLocalization
            | None
        ) = field(
            default=None,
            metadata={
                "name": "departureLocalization",
                "type": "Element",
            },
        )
        arrival_localization: (
            FareMasterPricerTravelBoardSearch.Itinerary.ArrivalLocalization
            | None
        ) = field(
            default=None,
            metadata={
                "name": "arrivalLocalization",
                "type": "Element",
            },
        )
        time_details: (
            FareMasterPricerTravelBoardSearch.Itinerary.TimeDetails | None
        ) = field(
            default=None,
            metadata={
                "name": "timeDetails",
                "type": "Element",
            },
        )
        flight_info: (
            FareMasterPricerTravelBoardSearch.Itinerary.FlightInfo | None
        ) = field(
            default=None,
            metadata={
                "name": "flightInfo",
                "type": "Element",
            },
        )
        family_information: (
            FareMasterPricerTravelBoardSearch.Itinerary.FamilyInformation
            | None
        ) = field(
            default=None,
            metadata={
                "name": "familyInformation",
                "type": "Element",
            },
        )
        value_search: list[
            FareMasterPricerTravelBoardSearch.Itinerary.ValueSearch
        ] = field(
            default_factory=list,
            metadata={
                "name": "valueSearch",
                "type": "Element",
                "max_occurs": 99,
            },
        )
        group_of_flights: list[
            FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights
        ] = field(
            default_factory=list,
            metadata={
                "name": "groupOfFlights",
                "type": "Element",
                "max_occurs": 6,
            },
        )
        flight_info_pnr: list[
            FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr
        ] = field(
            default_factory=list,
            metadata={
                "name": "flightInfoPNR",
                "type": "Element",
                "max_occurs": 4,
            },
        )
        requested_segment_action: (
            FareMasterPricerTravelBoardSearch.Itinerary.RequestedSegmentAction
            | None
        ) = field(
            default=None,
            metadata={
                "name": "requestedSegmentAction",
                "type": "Element",
            },
        )
        attributes: (
            FareMasterPricerTravelBoardSearch.Itinerary.Attributes | None
        ) = field(
            default=None,
            metadata={
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class RequestedSegmentRef:
            seg_ref: Decimal = field(
                metadata={
                    "name": "segRef",
                    "type": "Element",
                }
            )
            location_forcing: list[
                FareMasterPricerTravelBoardSearch.Itinerary.RequestedSegmentRef.LocationForcing
            ] = field(
                default_factory=list,
                metadata={
                    "name": "locationForcing",
                    "type": "Element",
                    "max_occurs": 2,
                },
            )

            @dataclass(kw_only=True)
            class LocationForcing:
                airport_city_qualifier: str = field(
                    metadata={
                        "name": "airportCityQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 1,
                    }
                )
                segment_number: Decimal = field(
                    metadata={
                        "name": "segmentNumber",
                        "type": "Element",
                    }
                )

        @dataclass(kw_only=True)
        class DepartureLocalization:
            departure_point: (
                FareMasterPricerTravelBoardSearch.Itinerary.DepartureLocalization.DeparturePoint
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "departurePoint",
                    "type": "Element",
                },
            )
            dep_multi_city: list[
                FareMasterPricerTravelBoardSearch.Itinerary.DepartureLocalization.DepMultiCity
            ] = field(
                default_factory=list,
                metadata={
                    "name": "depMultiCity",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )
            first_pnr_segment_ref: (
                FareMasterPricerTravelBoardSearch.Itinerary.DepartureLocalization.FirstPnrSegmentRef
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "firstPnrSegmentRef",
                    "type": "Element",
                },
            )
            attribute_details: list[
                FareMasterPricerTravelBoardSearch.Itinerary.DepartureLocalization.AttributeDetails
            ] = field(
                default_factory=list,
                metadata={
                    "name": "attributeDetails",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )

            @dataclass(kw_only=True)
            class DeparturePoint:
                distance: Decimal | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                    },
                )
                distance_unit: str | None = field(
                    default=None,
                    metadata={
                        "name": "distanceUnit",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                location_id: str | None = field(
                    default=None,
                    metadata={
                        "name": "locationId",
                        "type": "Element",
                        "min_length": 3,
                        "max_length": 5,
                    },
                )
                airport_city_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "airportCityQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 1,
                    },
                )
                latitude: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 6,
                        "max_length": 6,
                    },
                )
                longitude: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 6,
                        "max_length": 6,
                    },
                )

            @dataclass(kw_only=True)
            class DepMultiCity:
                location_id: str = field(
                    metadata={
                        "name": "locationId",
                        "type": "Element",
                        "min_length": 3,
                        "max_length": 5,
                    }
                )
                airport_city_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "airportCityQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 1,
                    },
                )

            @dataclass(kw_only=True)
            class FirstPnrSegmentRef:
                pnr_segment_tattoo: Decimal | None = field(
                    default=None,
                    metadata={
                        "name": "pnrSegmentTattoo",
                        "type": "Element",
                    },
                )
                pnr_segment_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "pnrSegmentQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 1,
                    },
                )

            @dataclass(kw_only=True)
            class AttributeDetails:
                type_value: str | None = field(
                    default=None,
                    metadata={
                        "name": "type",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 5,
                    },
                )
                value: list[str] = field(
                    default_factory=list,
                    metadata={
                        "type": "Element",
                        "max_occurs": 10,
                        "min_length": 1,
                        "max_length": 20,
                    },
                )

        @dataclass(kw_only=True)
        class ArrivalLocalization:
            arrival_point_details: (
                FareMasterPricerTravelBoardSearch.Itinerary.ArrivalLocalization.ArrivalPointDetails
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "arrivalPointDetails",
                    "type": "Element",
                },
            )
            arrival_multi_city: list[
                FareMasterPricerTravelBoardSearch.Itinerary.ArrivalLocalization.ArrivalMultiCity
            ] = field(
                default_factory=list,
                metadata={
                    "name": "arrivalMultiCity",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )
            attribute_details: list[
                FareMasterPricerTravelBoardSearch.Itinerary.ArrivalLocalization.AttributeDetails
            ] = field(
                default_factory=list,
                metadata={
                    "name": "attributeDetails",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )

            @dataclass(kw_only=True)
            class ArrivalPointDetails:
                distance: Decimal | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                    },
                )
                distance_unit: str | None = field(
                    default=None,
                    metadata={
                        "name": "distanceUnit",
                        "type": "Element",
                        "min_length": 0,
                        "max_length": 3,
                    },
                )
                location_id: str | None = field(
                    default=None,
                    metadata={
                        "name": "locationId",
                        "type": "Element",
                        "min_length": 3,
                        "max_length": 5,
                    },
                )
                airport_city_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "airportCityQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 1,
                    },
                )
                latitude: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 6,
                        "max_length": 6,
                    },
                )
                longitude: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 6,
                        "max_length": 6,
                    },
                )

            @dataclass(kw_only=True)
            class ArrivalMultiCity:
                location_id: str = field(
                    metadata={
                        "name": "locationId",
                        "type": "Element",
                        "min_length": 3,
                        "max_length": 5,
                    }
                )
                airport_city_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "airportCityQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 1,
                    },
                )

            @dataclass(kw_only=True)
            class AttributeDetails:
                type_value: str | None = field(
                    default=None,
                    metadata={
                        "name": "type",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 5,
                    },
                )
                value: list[str] = field(
                    default_factory=list,
                    metadata={
                        "type": "Element",
                        "max_occurs": 10,
                        "min_length": 1,
                        "max_length": 20,
                    },
                )

        @dataclass(kw_only=True)
        class TimeDetails:
            first_date_time_detail: FareMasterPricerTravelBoardSearch.Itinerary.TimeDetails.FirstDateTimeDetail = field(
                metadata={
                    "name": "firstDateTimeDetail",
                    "type": "Element",
                }
            )
            range_of_date: (
                FareMasterPricerTravelBoardSearch.Itinerary.TimeDetails.RangeOfDate
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "rangeOfDate",
                    "type": "Element",
                },
            )
            trip_details: (
                FareMasterPricerTravelBoardSearch.Itinerary.TimeDetails.TripDetails
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "tripDetails",
                    "type": "Element",
                },
            )

            @dataclass(kw_only=True)
            class FirstDateTimeDetail:
                time_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "timeQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                date: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 6,
                        "max_length": 6,
                    },
                )
                time: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 4,
                        "max_length": 4,
                    },
                )
                time_window: str | None = field(
                    default=None,
                    metadata={
                        "name": "timeWindow",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )

            @dataclass(kw_only=True)
            class RangeOfDate:
                range_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "rangeQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                day_interval: Decimal | None = field(
                    default=None,
                    metadata={
                        "name": "dayInterval",
                        "type": "Element",
                    },
                )
                time_atdestination: str | None = field(
                    default=None,
                    metadata={
                        "name": "timeAtdestination",
                        "type": "Element",
                        "min_length": 4,
                        "max_length": 4,
                    },
                )

            @dataclass(kw_only=True)
            class TripDetails:
                flexibility_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "flexibilityQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                trip_interval: Decimal | None = field(
                    default=None,
                    metadata={
                        "name": "tripInterval",
                        "type": "Element",
                    },
                )
                trip_duration: Decimal | None = field(
                    default=None,
                    metadata={
                        "name": "tripDuration",
                        "type": "Element",
                    },
                )

        @dataclass(kw_only=True)
        class FlightInfo:
            cabin_id: (
                FareMasterPricerTravelBoardSearch.Itinerary.FlightInfo.CabinId
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "cabinId",
                    "type": "Element",
                },
            )
            company_identity: list[
                FareMasterPricerTravelBoardSearch.Itinerary.FlightInfo.CompanyIdentity
            ] = field(
                default_factory=list,
                metadata={
                    "name": "companyIdentity",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )
            flight_detail: (
                FareMasterPricerTravelBoardSearch.Itinerary.FlightInfo.FlightDetail
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "flightDetail",
                    "type": "Element",
                },
            )
            inclusion_detail: list[
                FareMasterPricerTravelBoardSearch.Itinerary.FlightInfo.InclusionDetail
            ] = field(
                default_factory=list,
                metadata={
                    "name": "inclusionDetail",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )
            exclusion_detail: list[
                FareMasterPricerTravelBoardSearch.Itinerary.FlightInfo.ExclusionDetail
            ] = field(
                default_factory=list,
                metadata={
                    "name": "exclusionDetail",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )
            unit_number_detail: list[
                FareMasterPricerTravelBoardSearch.Itinerary.FlightInfo.UnitNumberDetail
            ] = field(
                default_factory=list,
                metadata={
                    "name": "unitNumberDetail",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )

            @dataclass(kw_only=True)
            class CabinId:
                cabin_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "cabinQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 2,
                    },
                )
                cabin: list[str] = field(
                    default_factory=list,
                    metadata={
                        "type": "Element",
                        "max_occurs": 5,
                        "min_length": 0,
                        "max_length": 1,
                    },
                )

            @dataclass(kw_only=True)
            class CompanyIdentity:
                carrier_qualifier: str = field(
                    metadata={
                        "name": "carrierQualifier",
                        "type": "Element",
                        "min_length": 0,
                        "max_length": 1,
                    }
                )
                carrier_id: list[str] = field(
                    default_factory=list,
                    metadata={
                        "name": "carrierId",
                        "type": "Element",
                        "min_occurs": 1,
                        "max_occurs": 99,
                        "min_length": 2,
                        "max_length": 3,
                    },
                )

            @dataclass(kw_only=True)
            class FlightDetail:
                flight_type: list[str] = field(
                    default_factory=list,
                    metadata={
                        "name": "flightType",
                        "type": "Element",
                        "max_occurs": 9,
                        "min_length": 1,
                        "max_length": 2,
                    },
                )

            @dataclass(kw_only=True)
            class InclusionDetail:
                inclusion_identifier: str = field(
                    metadata={
                        "name": "inclusionIdentifier",
                        "type": "Element",
                        "min_length": 0,
                        "max_length": 1,
                    }
                )
                location_id: str = field(
                    metadata={
                        "name": "locationId",
                        "type": "Element",
                        "min_length": 3,
                        "max_length": 5,
                    }
                )
                airport_city_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "airportCityQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 1,
                    },
                )

            @dataclass(kw_only=True)
            class ExclusionDetail:
                exclusion_identifier: str = field(
                    metadata={
                        "name": "exclusionIdentifier",
                        "type": "Element",
                        "min_length": 0,
                        "max_length": 1,
                    }
                )
                location_id: str = field(
                    metadata={
                        "name": "locationId",
                        "type": "Element",
                        "min_length": 3,
                        "max_length": 5,
                    }
                )
                airport_city_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "airportCityQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 1,
                    },
                )

            @dataclass(kw_only=True)
            class UnitNumberDetail:
                number_of_units: Decimal = field(
                    metadata={
                        "name": "numberOfUnits",
                        "type": "Element",
                    }
                )
                type_of_unit: str = field(
                    metadata={
                        "name": "typeOfUnit",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    }
                )

        @dataclass(kw_only=True)
        class FamilyInformation:
            commercial_family_details: list[
                FareMasterPricerTravelBoardSearch.Itinerary.FamilyInformation.CommercialFamilyDetails
            ] = field(
                default_factory=list,
                metadata={
                    "name": "commercialFamilyDetails",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )

            @dataclass(kw_only=True)
            class CommercialFamilyDetails:
                commercial_family: str = field(
                    metadata={
                        "name": "commercialFamily",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 10,
                    }
                )

        @dataclass(kw_only=True)
        class ValueSearch:
            criteria_name: str | None = field(
                default=None,
                metadata={
                    "name": "criteriaName",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 50,
                },
            )
            criteria_code: str | None = field(
                default=None,
                metadata={
                    "name": "criteriaCode",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                },
            )
            value: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 18,
                },
            )
            criteria_details: list[
                FareMasterPricerTravelBoardSearch.Itinerary.ValueSearch.CriteriaDetails
            ] = field(
                default_factory=list,
                metadata={
                    "name": "criteriaDetails",
                    "type": "Element",
                    "max_occurs": 10,
                },
            )

            @dataclass(kw_only=True)
            class CriteriaDetails:
                type_value: str | None = field(
                    default=None,
                    metadata={
                        "name": "type",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                value: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 18,
                    },
                )
                attribute: list[str] = field(
                    default_factory=list,
                    metadata={
                        "type": "Element",
                        "max_occurs": 99,
                        "min_length": 1,
                        "max_length": 9,
                    },
                )

        @dataclass(kw_only=True)
        class GroupOfFlights:
            prop_flight_gr_detail: FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.PropFlightGrDetail = field(
                metadata={
                    "name": "propFlightGrDetail",
                    "type": "Element",
                }
            )
            price_to_beat: (
                FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.PriceToBeat
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "priceToBeat",
                    "type": "Element",
                },
            )
            flight_details: list[
                FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails
            ] = field(
                default_factory=list,
                metadata={
                    "name": "flightDetails",
                    "type": "Element",
                    "min_occurs": 1,
                    "max_occurs": 4,
                },
            )

            @dataclass(kw_only=True)
            class PropFlightGrDetail:
                flight_proposal: list[
                    FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.PropFlightGrDetail.FlightProposal
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "flightProposal",
                        "type": "Element",
                        "min_occurs": 1,
                        "max_occurs": 9,
                    },
                )
                flight_characteristic: str | None = field(
                    default=None,
                    metadata={
                        "name": "flightCharacteristic",
                        "type": "Element",
                        "min_length": 0,
                        "max_length": 3,
                    },
                )
                maj_cabin: str | None = field(
                    default=None,
                    metadata={
                        "name": "majCabin",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 1,
                    },
                )

                @dataclass(kw_only=True)
                class FlightProposal:
                    ref: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 6,
                        },
                    )
                    unit_qualifier: str | None = field(
                        default=None,
                        metadata={
                            "name": "unitQualifier",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )

            @dataclass(kw_only=True)
            class PriceToBeat:
                money_info: FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.PriceToBeat.MoneyInfo = field(
                    metadata={
                        "name": "moneyInfo",
                        "type": "Element",
                    }
                )
                additional_money_info: list[
                    FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.PriceToBeat.AdditionalMoneyInfo
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "additionalMoneyInfo",
                        "type": "Element",
                        "max_occurs": 19,
                    },
                )

                @dataclass(kw_only=True)
                class MoneyInfo:
                    qualifier: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )
                    amount: Decimal = field(
                        metadata={
                            "type": "Element",
                        }
                    )
                    currency: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )

                @dataclass(kw_only=True)
                class AdditionalMoneyInfo:
                    qualifier: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )
                    amount: Decimal = field(
                        metadata={
                            "type": "Element",
                        }
                    )
                    currency: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )
                    location_id: str | None = field(
                        default=None,
                        metadata={
                            "name": "locationId",
                            "type": "Element",
                            "min_length": 3,
                            "max_length": 3,
                        },
                    )

            @dataclass(kw_only=True)
            class FlightDetails:
                flight_information: FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.FlightInformation = field(
                    metadata={
                        "name": "flightInformation",
                        "type": "Element",
                    }
                )
                avl_info: list[
                    FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.AvlInfo
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "avlInfo",
                        "type": "Element",
                        "max_occurs": 6,
                    },
                )
                technical_stop: list[
                    FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.TechnicalStop
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "technicalStop",
                        "type": "Element",
                        "max_occurs": 5,
                    },
                )
                commercial_agreement: (
                    FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.CommercialAgreement
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "commercialAgreement",
                        "type": "Element",
                    },
                )
                add_info: (
                    FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.AddInfo
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "addInfo",
                        "type": "Element",
                    },
                )
                terminal_equipment_details: list[
                    FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.TerminalEquipmentDetails
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "terminalEquipmentDetails",
                        "type": "Element",
                        "max_occurs": 2,
                    },
                )
                reservation_info: (
                    FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.ReservationInfo
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "reservationInfo",
                        "type": "Element",
                    },
                )
                price_to_beat: (
                    FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.PriceToBeat
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "priceToBeat",
                        "type": "Element",
                    },
                )

                @dataclass(kw_only=True)
                class FlightInformation:
                    product_date_time: FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.FlightInformation.ProductDateTime = field(
                        metadata={
                            "name": "productDateTime",
                            "type": "Element",
                        }
                    )
                    location: list[
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.FlightInformation.Location
                    ] = field(
                        default_factory=list,
                        metadata={
                            "type": "Element",
                            "min_occurs": 1,
                            "max_occurs": 2,
                        },
                    )
                    company_id: (
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.FlightInformation.CompanyId
                        | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "companyId",
                            "type": "Element",
                        },
                    )
                    flight_ortrain_number: str | None = field(
                        default=None,
                        metadata={
                            "name": "flightOrtrainNumber",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 8,
                        },
                    )
                    product_detail: (
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.FlightInformation.ProductDetail
                        | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "productDetail",
                            "type": "Element",
                        },
                    )
                    add_product_detail: (
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.FlightInformation.AddProductDetail
                        | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "addProductDetail",
                            "type": "Element",
                        },
                    )
                    attribute_details: list[
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.FlightInformation.AttributeDetails
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "attributeDetails",
                            "type": "Element",
                            "max_occurs": 20,
                        },
                    )

                    @dataclass(kw_only=True)
                    class ProductDateTime:
                        date_of_departure: str = field(
                            metadata={
                                "name": "dateOfDeparture",
                                "type": "Element",
                                "min_length": 6,
                                "max_length": 6,
                            }
                        )
                        time_of_departure: str | None = field(
                            default=None,
                            metadata={
                                "name": "timeOfDeparture",
                                "type": "Element",
                                "min_length": 4,
                                "max_length": 4,
                            },
                        )
                        date_of_arrival: str | None = field(
                            default=None,
                            metadata={
                                "name": "dateOfArrival",
                                "type": "Element",
                                "min_length": 6,
                                "max_length": 6,
                            },
                        )
                        time_of_arrival: str | None = field(
                            default=None,
                            metadata={
                                "name": "timeOfArrival",
                                "type": "Element",
                                "min_length": 4,
                                "max_length": 4,
                            },
                        )
                        date_variation: str | None = field(
                            default=None,
                            metadata={
                                "name": "dateVariation",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 1,
                            },
                        )

                    @dataclass(kw_only=True)
                    class Location:
                        location_id: str = field(
                            metadata={
                                "name": "locationId",
                                "type": "Element",
                                "min_length": 3,
                                "max_length": 5,
                            }
                        )
                        airport_city_qualifier: str | None = field(
                            default=None,
                            metadata={
                                "name": "airportCityQualifier",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 1,
                            },
                        )
                        terminal: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 5,
                            },
                        )

                    @dataclass(kw_only=True)
                    class CompanyId:
                        marketing_carrier: str = field(
                            metadata={
                                "name": "marketingCarrier",
                                "type": "Element",
                                "min_length": 2,
                                "max_length": 3,
                            }
                        )
                        operating_carrier: str | None = field(
                            default=None,
                            metadata={
                                "name": "operatingCarrier",
                                "type": "Element",
                                "min_length": 2,
                                "max_length": 3,
                            },
                        )

                    @dataclass(kw_only=True)
                    class ProductDetail:
                        equipment_type: str | None = field(
                            default=None,
                            metadata={
                                "name": "equipmentType",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        operating_day: str | None = field(
                            default=None,
                            metadata={
                                "name": "operatingDay",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 7,
                            },
                        )
                        tech_stop_number: Decimal | None = field(
                            default=None,
                            metadata={
                                "name": "techStopNumber",
                                "type": "Element",
                            },
                        )
                        location_id: list[str] = field(
                            default_factory=list,
                            metadata={
                                "name": "locationId",
                                "type": "Element",
                                "max_occurs": 3,
                                "min_length": 3,
                                "max_length": 5,
                            },
                        )

                    @dataclass(kw_only=True)
                    class AddProductDetail:
                        last_seat_available: str | None = field(
                            default=None,
                            metadata={
                                "name": "lastSeatAvailable",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 1,
                            },
                        )
                        level_of_access: str | None = field(
                            default=None,
                            metadata={
                                "name": "levelOfAccess",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        electronic_ticketing: str | None = field(
                            default=None,
                            metadata={
                                "name": "electronicTicketing",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 1,
                            },
                        )
                        operational_suffix: str | None = field(
                            default=None,
                            metadata={
                                "name": "operationalSuffix",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 1,
                            },
                        )
                        product_detail_qualifier: str | None = field(
                            default=None,
                            metadata={
                                "name": "productDetailQualifier",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        flight_characteristic: list[str] = field(
                            default_factory=list,
                            metadata={
                                "name": "flightCharacteristic",
                                "type": "Element",
                                "max_occurs": 9,
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )

                    @dataclass(kw_only=True)
                    class AttributeDetails:
                        attribute_type: str = field(
                            metadata={
                                "name": "attributeType",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 5,
                            }
                        )
                        attribute_description: str | None = field(
                            default=None,
                            metadata={
                                "name": "attributeDescription",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 10,
                            },
                        )

                @dataclass(kw_only=True)
                class AvlInfo:
                    cabin_product: list[
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.AvlInfo.CabinProduct
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "cabinProduct",
                            "type": "Element",
                            "max_occurs": 26,
                        },
                    )
                    context_details: (
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.AvlInfo.ContextDetails
                        | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "contextDetails",
                            "type": "Element",
                        },
                    )

                    @dataclass(kw_only=True)
                    class CabinProduct:
                        rbd: str = field(
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 1,
                            }
                        )
                        booking_modifier: str | None = field(
                            default=None,
                            metadata={
                                "name": "bookingModifier",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 1,
                            },
                        )
                        cabin: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 1,
                            },
                        )
                        avl_status: str | None = field(
                            default=None,
                            metadata={
                                "name": "avlStatus",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )

                    @dataclass(kw_only=True)
                    class ContextDetails:
                        avl: list[str] = field(
                            default_factory=list,
                            metadata={
                                "type": "Element",
                                "min_occurs": 1,
                                "max_occurs": 9,
                                "min_length": 1,
                                "max_length": 6,
                            },
                        )

                @dataclass(kw_only=True)
                class TechnicalStop:
                    stop_details: list[
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.TechnicalStop.StopDetails
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "stopDetails",
                            "type": "Element",
                            "min_occurs": 1,
                            "max_occurs": 2,
                        },
                    )

                    @dataclass(kw_only=True)
                    class StopDetails:
                        date_qualifier: str | None = field(
                            default=None,
                            metadata={
                                "name": "dateQualifier",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        date: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 6,
                                "max_length": 6,
                            },
                        )
                        first_time: str | None = field(
                            default=None,
                            metadata={
                                "name": "firstTime",
                                "type": "Element",
                                "min_length": 4,
                                "max_length": 4,
                            },
                        )
                        equipement_type: str | None = field(
                            default=None,
                            metadata={
                                "name": "equipementType",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        location_id: str | None = field(
                            default=None,
                            metadata={
                                "name": "locationId",
                                "type": "Element",
                                "min_length": 3,
                                "max_length": 5,
                            },
                        )

                @dataclass(kw_only=True)
                class CommercialAgreement:
                    codeshare_details: (
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.CommercialAgreement.CodeshareDetails
                        | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "codeshareDetails",
                            "type": "Element",
                        },
                    )
                    other_codeshare_details: list[
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.CommercialAgreement.OtherCodeshareDetails
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "otherCodeshareDetails",
                            "type": "Element",
                            "max_occurs": 9,
                        },
                    )

                    @dataclass(kw_only=True)
                    class CodeshareDetails:
                        code_share_type: str | None = field(
                            default=None,
                            metadata={
                                "name": "codeShareType",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 1,
                            },
                        )
                        airline_designator: str | None = field(
                            default=None,
                            metadata={
                                "name": "airlineDesignator",
                                "type": "Element",
                                "min_length": 2,
                                "max_length": 3,
                            },
                        )
                        flight_number: Decimal | None = field(
                            default=None,
                            metadata={
                                "name": "flightNumber",
                                "type": "Element",
                            },
                        )

                    @dataclass(kw_only=True)
                    class OtherCodeshareDetails:
                        code_share_type: str | None = field(
                            default=None,
                            metadata={
                                "name": "codeShareType",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 1,
                            },
                        )
                        airline_designator: str | None = field(
                            default=None,
                            metadata={
                                "name": "airlineDesignator",
                                "type": "Element",
                                "min_length": 2,
                                "max_length": 3,
                            },
                        )
                        flight_number: Decimal | None = field(
                            default=None,
                            metadata={
                                "name": "flightNumber",
                                "type": "Element",
                            },
                        )

                @dataclass(kw_only=True)
                class AddInfo:
                    status: list[str] = field(
                        default_factory=list,
                        metadata={
                            "type": "Element",
                            "max_occurs": 2,
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )
                    date_time_period_details: (
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.AddInfo.DateTimePeriodDetails
                        | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "dateTimePeriodDetails",
                            "type": "Element",
                        },
                    )
                    reference_number: str | None = field(
                        default=None,
                        metadata={
                            "name": "referenceNumber",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 35,
                        },
                    )
                    product_identification: list[str] = field(
                        default_factory=list,
                        metadata={
                            "name": "productIdentification",
                            "type": "Element",
                            "max_occurs": 2,
                            "min_length": 1,
                            "max_length": 35,
                        },
                    )

                    @dataclass(kw_only=True)
                    class DateTimePeriodDetails:
                        qualifier: str = field(
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            }
                        )
                        value: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 35,
                            },
                        )

                @dataclass(kw_only=True)
                class TerminalEquipmentDetails:
                    leg_details: (
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.TerminalEquipmentDetails.LegDetails
                        | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "legDetails",
                            "type": "Element",
                        },
                    )
                    departure_station_info: (
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.TerminalEquipmentDetails.DepartureStationInfo
                        | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "departureStationInfo",
                            "type": "Element",
                        },
                    )
                    arrival_station_info: (
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.TerminalEquipmentDetails.ArrivalStationInfo
                        | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "arrivalStationInfo",
                            "type": "Element",
                        },
                    )
                    mileage_time_details: (
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.TerminalEquipmentDetails.MileageTimeDetails
                        | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "mileageTimeDetails",
                            "type": "Element",
                        },
                    )

                    @dataclass(kw_only=True)
                    class LegDetails:
                        equipment: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        duration: Decimal | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                            },
                        )
                        complexing_flight_indicator: str | None = field(
                            default=None,
                            metadata={
                                "name": "complexingFlightIndicator",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 1,
                            },
                        )

                    @dataclass(kw_only=True)
                    class DepartureStationInfo:
                        terminal: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )

                    @dataclass(kw_only=True)
                    class ArrivalStationInfo:
                        terminal: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )

                    @dataclass(kw_only=True)
                    class MileageTimeDetails:
                        elapsed_ground_time: Decimal | None = field(
                            default=None,
                            metadata={
                                "name": "elapsedGroundTime",
                                "type": "Element",
                            },
                        )

                @dataclass(kw_only=True)
                class ReservationInfo:
                    booking: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 1,
                        },
                    )
                    identifier: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 1,
                        },
                    )
                    status: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )
                    item_number: Decimal | None = field(
                        default=None,
                        metadata={
                            "name": "itemNumber",
                            "type": "Element",
                        },
                    )
                    date_time_details: (
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.ReservationInfo.DateTimeDetails
                        | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "dateTimeDetails",
                            "type": "Element",
                        },
                    )
                    designator: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 1,
                        },
                    )
                    movement_type: str | None = field(
                        default=None,
                        metadata={
                            "name": "movementType",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )
                    product_type_details: (
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.ReservationInfo.ProductTypeDetails
                        | None
                    ) = field(
                        default=None,
                        metadata={
                            "name": "productTypeDetails",
                            "type": "Element",
                        },
                    )

                    @dataclass(kw_only=True)
                    class DateTimeDetails:
                        date: str = field(
                            metadata={
                                "type": "Element",
                                "min_length": 6,
                                "max_length": 6,
                            }
                        )
                        time: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 4,
                                "max_length": 4,
                            },
                        )

                    @dataclass(kw_only=True)
                    class ProductTypeDetails:
                        sequence_number: str | None = field(
                            default=None,
                            metadata={
                                "name": "sequenceNumber",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 6,
                            },
                        )
                        availability_context: str | None = field(
                            default=None,
                            metadata={
                                "name": "availabilityContext",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 6,
                            },
                        )

                @dataclass(kw_only=True)
                class PriceToBeat:
                    money_info: FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.PriceToBeat.MoneyInfo = field(
                        metadata={
                            "name": "moneyInfo",
                            "type": "Element",
                        }
                    )
                    additional_money_info: list[
                        FareMasterPricerTravelBoardSearch.Itinerary.GroupOfFlights.FlightDetails.PriceToBeat.AdditionalMoneyInfo
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "additionalMoneyInfo",
                            "type": "Element",
                            "max_occurs": 19,
                        },
                    )

                    @dataclass(kw_only=True)
                    class MoneyInfo:
                        qualifier: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        amount: Decimal = field(
                            metadata={
                                "type": "Element",
                            }
                        )
                        currency: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )

                    @dataclass(kw_only=True)
                    class AdditionalMoneyInfo:
                        qualifier: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        amount: Decimal = field(
                            metadata={
                                "type": "Element",
                            }
                        )
                        currency: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        location_id: str | None = field(
                            default=None,
                            metadata={
                                "name": "locationId",
                                "type": "Element",
                                "min_length": 3,
                                "max_length": 3,
                            },
                        )

        @dataclass(kw_only=True)
        class FlightInfoPnr:
            travel_response_details: FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TravelResponseDetails = field(
                metadata={
                    "name": "travelResponseDetails",
                    "type": "Element",
                }
            )
            time_table_date: (
                FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TimeTableDate
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "timeTableDate",
                    "type": "Element",
                },
            )
            terminal_equipment_details: list[
                FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TerminalEquipmentDetails
            ] = field(
                default_factory=list,
                metadata={
                    "name": "terminalEquipmentDetails",
                    "type": "Element",
                    "max_occurs": 2,
                },
            )
            codeshare_data: (
                FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.CodeshareData
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "codeshareData",
                    "type": "Element",
                },
            )
            disclosure: (
                FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.Disclosure
                | None
            ) = field(
                default=None,
                metadata={
                    "type": "Element",
                },
            )
            stop_details: (
                FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.StopDetails
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "stopDetails",
                    "type": "Element",
                },
            )
            traffic_restriction_data: (
                FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TrafficRestrictionData
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "trafficRestrictionData",
                    "type": "Element",
                },
            )
            reservation_info: (
                FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.ReservationInfo
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "reservationInfo",
                    "type": "Element",
                },
            )
            incidental_stop_info: list[
                FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.IncidentalStopInfo
            ] = field(
                default_factory=list,
                metadata={
                    "name": "incidentalStopInfo",
                    "type": "Element",
                    "max_occurs": 8,
                },
            )

            @dataclass(kw_only=True)
            class TravelResponseDetails:
                flight_date: (
                    FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TravelResponseDetails.FlightDate
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "flightDate",
                        "type": "Element",
                    },
                )
                board_point_details: FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TravelResponseDetails.BoardPointDetails = field(
                    metadata={
                        "name": "boardPointDetails",
                        "type": "Element",
                    }
                )
                offpoint_details: FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TravelResponseDetails.OffpointDetails = field(
                    metadata={
                        "name": "offpointDetails",
                        "type": "Element",
                    }
                )
                company_details: FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TravelResponseDetails.CompanyDetails = field(
                    metadata={
                        "name": "companyDetails",
                        "type": "Element",
                    }
                )
                flight_identification: (
                    FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TravelResponseDetails.FlightIdentification
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "flightIdentification",
                        "type": "Element",
                    },
                )
                flight_type_details: (
                    FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TravelResponseDetails.FlightTypeDetails
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "flightTypeDetails",
                        "type": "Element",
                    },
                )

                @dataclass(kw_only=True)
                class FlightDate:
                    departure_date: str | None = field(
                        default=None,
                        metadata={
                            "name": "departureDate",
                            "type": "Element",
                            "min_length": 8,
                            "max_length": 8,
                        },
                    )
                    departure_time: str | None = field(
                        default=None,
                        metadata={
                            "name": "departureTime",
                            "type": "Element",
                            "min_length": 4,
                            "max_length": 4,
                        },
                    )
                    arrival_date: str | None = field(
                        default=None,
                        metadata={
                            "name": "arrivalDate",
                            "type": "Element",
                            "min_length": 8,
                            "max_length": 8,
                        },
                    )
                    arrival_time: str | None = field(
                        default=None,
                        metadata={
                            "name": "arrivalTime",
                            "type": "Element",
                            "min_length": 4,
                            "max_length": 4,
                        },
                    )
                    date_variation: str | None = field(
                        default=None,
                        metadata={
                            "name": "dateVariation",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 1,
                        },
                    )

                @dataclass(kw_only=True)
                class BoardPointDetails:
                    true_location_id: str = field(
                        metadata={
                            "name": "trueLocationId",
                            "type": "Element",
                            "min_length": 3,
                            "max_length": 3,
                        }
                    )

                @dataclass(kw_only=True)
                class OffpointDetails:
                    true_location_id: str = field(
                        metadata={
                            "name": "trueLocationId",
                            "type": "Element",
                            "min_length": 3,
                            "max_length": 3,
                        }
                    )

                @dataclass(kw_only=True)
                class CompanyDetails:
                    marketing_company: str = field(
                        metadata={
                            "name": "marketingCompany",
                            "type": "Element",
                            "min_length": 2,
                            "max_length": 3,
                        }
                    )

                @dataclass(kw_only=True)
                class FlightIdentification:
                    flight_number: Decimal = field(
                        metadata={
                            "name": "flightNumber",
                            "type": "Element",
                        }
                    )
                    operational_suffix: str | None = field(
                        default=None,
                        metadata={
                            "name": "operationalSuffix",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 1,
                        },
                    )

                @dataclass(kw_only=True)
                class FlightTypeDetails:
                    flight_indicator: list[str] = field(
                        default_factory=list,
                        metadata={
                            "name": "flightIndicator",
                            "type": "Element",
                            "min_occurs": 1,
                            "max_occurs": 5,
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )

            @dataclass(kw_only=True)
            class TimeTableDate:
                begin_date_time: (
                    FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TimeTableDate.BeginDateTime
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "beginDateTime",
                        "type": "Element",
                    },
                )
                end_date_time: (
                    FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TimeTableDate.EndDateTime
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "endDateTime",
                        "type": "Element",
                    },
                )
                frequency: (
                    FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TimeTableDate.Frequency
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "type": "Element",
                    },
                )

                @dataclass(kw_only=True)
                class BeginDateTime:
                    year: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 4,
                            "max_length": 4,
                        },
                    )
                    month: Decimal | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                        },
                    )
                    day: Decimal | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                        },
                    )

                @dataclass(kw_only=True)
                class EndDateTime:
                    year: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 4,
                            "max_length": 4,
                        },
                    )
                    month: Decimal | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                        },
                    )
                    day: Decimal | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                        },
                    )

                @dataclass(kw_only=True)
                class Frequency:
                    qualifier: str = field(
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        }
                    )
                    value: list[str] = field(
                        default_factory=list,
                        metadata={
                            "type": "Element",
                            "max_occurs": 7,
                            "min_length": 1,
                            "max_length": 1,
                        },
                    )

            @dataclass(kw_only=True)
            class TerminalEquipmentDetails:
                leg_details: (
                    FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TerminalEquipmentDetails.LegDetails
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "legDetails",
                        "type": "Element",
                    },
                )
                departure_station_info: (
                    FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TerminalEquipmentDetails.DepartureStationInfo
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "departureStationInfo",
                        "type": "Element",
                    },
                )
                arrival_station_info: (
                    FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TerminalEquipmentDetails.ArrivalStationInfo
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "arrivalStationInfo",
                        "type": "Element",
                    },
                )
                mileage_time_details: (
                    FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TerminalEquipmentDetails.MileageTimeDetails
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "mileageTimeDetails",
                        "type": "Element",
                    },
                )

                @dataclass(kw_only=True)
                class LegDetails:
                    equipment: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )
                    duration: Decimal | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                        },
                    )
                    complexing_flight_indicator: str | None = field(
                        default=None,
                        metadata={
                            "name": "complexingFlightIndicator",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 1,
                        },
                    )

                @dataclass(kw_only=True)
                class DepartureStationInfo:
                    terminal: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )

                @dataclass(kw_only=True)
                class ArrivalStationInfo:
                    terminal: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )

                @dataclass(kw_only=True)
                class MileageTimeDetails:
                    elapsed_ground_time: Decimal | None = field(
                        default=None,
                        metadata={
                            "name": "elapsedGroundTime",
                            "type": "Element",
                        },
                    )

            @dataclass(kw_only=True)
            class CodeshareData:
                codeshare_details: FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.CodeshareData.CodeshareDetails = field(
                    metadata={
                        "name": "codeshareDetails",
                        "type": "Element",
                    }
                )
                other_codeshare_details: list[
                    FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.CodeshareData.OtherCodeshareDetails
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "otherCodeshareDetails",
                        "type": "Element",
                        "max_occurs": 8,
                    },
                )

                @dataclass(kw_only=True)
                class CodeshareDetails:
                    transport_stage_qualifier: str = field(
                        metadata={
                            "name": "transportStageQualifier",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 1,
                        }
                    )
                    airline_designator: str | None = field(
                        default=None,
                        metadata={
                            "name": "airlineDesignator",
                            "type": "Element",
                            "min_length": 2,
                            "max_length": 3,
                        },
                    )
                    flight_number: Decimal | None = field(
                        default=None,
                        metadata={
                            "name": "flightNumber",
                            "type": "Element",
                        },
                    )
                    operational_suffix: str | None = field(
                        default=None,
                        metadata={
                            "name": "operationalSuffix",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 1,
                        },
                    )

                @dataclass(kw_only=True)
                class OtherCodeshareDetails:
                    transport_stage_qualifier: str = field(
                        metadata={
                            "name": "transportStageQualifier",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 1,
                        }
                    )
                    airline_designator: str | None = field(
                        default=None,
                        metadata={
                            "name": "airlineDesignator",
                            "type": "Element",
                            "min_length": 2,
                            "max_length": 3,
                        },
                    )
                    flight_number: Decimal | None = field(
                        default=None,
                        metadata={
                            "name": "flightNumber",
                            "type": "Element",
                        },
                    )
                    operational_suffix: str | None = field(
                        default=None,
                        metadata={
                            "name": "operationalSuffix",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 1,
                        },
                    )

            @dataclass(kw_only=True)
            class Disclosure:
                free_text_details: FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.Disclosure.FreeTextDetails = field(
                    metadata={
                        "name": "freeTextDetails",
                        "type": "Element",
                    }
                )
                free_text: str = field(
                    metadata={
                        "name": "freeText",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 70,
                    }
                )

                @dataclass(kw_only=True)
                class FreeTextDetails:
                    text_subject_qualifier: str = field(
                        metadata={
                            "name": "textSubjectQualifier",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        }
                    )
                    information_type: str | None = field(
                        default=None,
                        metadata={
                            "name": "informationType",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 4,
                        },
                    )
                    source: str = field(
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        }
                    )
                    encoding: str = field(
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        }
                    )

            @dataclass(kw_only=True)
            class StopDetails:
                routing_details: list[
                    FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.StopDetails.RoutingDetails
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "routingDetails",
                        "type": "Element",
                        "max_occurs": 9,
                    },
                )

                @dataclass(kw_only=True)
                class RoutingDetails:
                    station: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 3,
                            "max_length": 3,
                        },
                    )

            @dataclass(kw_only=True)
            class TrafficRestrictionData:
                traffic_restriction_details: list[
                    FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.TrafficRestrictionData.TrafficRestrictionDetails
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "trafficRestrictionDetails",
                        "type": "Element",
                        "max_occurs": 5,
                    },
                )

                @dataclass(kw_only=True)
                class TrafficRestrictionDetails:
                    code: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )

            @dataclass(kw_only=True)
            class ReservationInfo:
                booking: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 1,
                    },
                )
                identifier: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 1,
                    },
                )
                status: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                item_number: Decimal | None = field(
                    default=None,
                    metadata={
                        "name": "itemNumber",
                        "type": "Element",
                    },
                )
                date_time_details: (
                    FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.ReservationInfo.DateTimeDetails
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "dateTimeDetails",
                        "type": "Element",
                    },
                )
                designator: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 1,
                    },
                )
                movement_type: str | None = field(
                    default=None,
                    metadata={
                        "name": "movementType",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                product_type_details: (
                    FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.ReservationInfo.ProductTypeDetails
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "productTypeDetails",
                        "type": "Element",
                    },
                )

                @dataclass(kw_only=True)
                class DateTimeDetails:
                    date: str = field(
                        metadata={
                            "type": "Element",
                            "min_length": 6,
                            "max_length": 6,
                        }
                    )
                    time: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 4,
                            "max_length": 4,
                        },
                    )

                @dataclass(kw_only=True)
                class ProductTypeDetails:
                    sequence_number: str | None = field(
                        default=None,
                        metadata={
                            "name": "sequenceNumber",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 6,
                        },
                    )
                    availability_context: str | None = field(
                        default=None,
                        metadata={
                            "name": "availabilityContext",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 6,
                        },
                    )

            @dataclass(kw_only=True)
            class IncidentalStopInfo:
                date_time_info: FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.IncidentalStopInfo.DateTimeInfo = field(
                    metadata={
                        "name": "dateTimeInfo",
                        "type": "Element",
                    }
                )

                @dataclass(kw_only=True)
                class DateTimeInfo:
                    date_time_details: list[
                        FareMasterPricerTravelBoardSearch.Itinerary.FlightInfoPnr.IncidentalStopInfo.DateTimeInfo.DateTimeDetails
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "dateTimeDetails",
                            "type": "Element",
                            "max_occurs": 2,
                        },
                    )

                    @dataclass(kw_only=True)
                    class DateTimeDetails:
                        qualifier: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        date: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 6,
                                "max_length": 6,
                            },
                        )
                        time: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 4,
                                "max_length": 4,
                            },
                        )
                        qualifier2: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        reserved1: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        reserved2: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 3,
                                "max_length": 5,
                            },
                        )

        @dataclass(kw_only=True)
        class RequestedSegmentAction:
            action_request_code: str = field(
                metadata={
                    "name": "actionRequestCode",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 3,
                }
            )
            product_details: (
                FareMasterPricerTravelBoardSearch.Itinerary.RequestedSegmentAction.ProductDetails
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "productDetails",
                    "type": "Element",
                },
            )

            @dataclass(kw_only=True)
            class ProductDetails:
                flight_number: str = field(
                    metadata={
                        "name": "flightNumber",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 5,
                    }
                )
                booking_class: str | None = field(
                    default=None,
                    metadata={
                        "name": "bookingClass",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 2,
                    },
                )
                operational_suffix: str | None = field(
                    default=None,
                    metadata={
                        "name": "operationalSuffix",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                modifier: list[str] = field(
                    default_factory=list,
                    metadata={
                        "type": "Element",
                        "max_occurs": 3,
                        "min_length": 1,
                        "max_length": 7,
                    },
                )

        @dataclass(kw_only=True)
        class Attributes:
            attribute_details: list[
                FareMasterPricerTravelBoardSearch.Itinerary.Attributes.AttributeDetails
            ] = field(
                default_factory=list,
                metadata={
                    "name": "attributeDetails",
                    "type": "Element",
                    "min_occurs": 1,
                    "max_occurs": 9,
                },
            )

            @dataclass(kw_only=True)
            class AttributeDetails:
                attribute_type: str = field(
                    metadata={
                        "name": "attributeType",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 5,
                    }
                )
                attribute_description: str | None = field(
                    default=None,
                    metadata={
                        "name": "attributeDescription",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 50,
                    },
                )

    @dataclass(kw_only=True)
    class TicketChangeInfo:
        ticket_number_details: FareMasterPricerTravelBoardSearch.TicketChangeInfo.TicketNumberDetails = field(
            metadata={
                "name": "ticketNumberDetails",
                "type": "Element",
            }
        )
        ticket_requested_segments: list[
            FareMasterPricerTravelBoardSearch.TicketChangeInfo.TicketRequestedSegments
        ] = field(
            default_factory=list,
            metadata={
                "name": "ticketRequestedSegments",
                "type": "Element",
                "max_occurs": 6,
            },
        )

        @dataclass(kw_only=True)
        class TicketNumberDetails:
            document_details: list[
                FareMasterPricerTravelBoardSearch.TicketChangeInfo.TicketNumberDetails.DocumentDetails
            ] = field(
                default_factory=list,
                metadata={
                    "name": "documentDetails",
                    "type": "Element",
                    "min_occurs": 1,
                    "max_occurs": 99,
                },
            )

            @dataclass(kw_only=True)
            class DocumentDetails:
                number: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 35,
                    },
                )

        @dataclass(kw_only=True)
        class TicketRequestedSegments:
            action_identification: FareMasterPricerTravelBoardSearch.TicketChangeInfo.TicketRequestedSegments.ActionIdentification = field(
                metadata={
                    "name": "actionIdentification",
                    "type": "Element",
                }
            )
            connect_point_details: (
                FareMasterPricerTravelBoardSearch.TicketChangeInfo.TicketRequestedSegments.ConnectPointDetails
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "connectPointDetails",
                    "type": "Element",
                },
            )

            @dataclass(kw_only=True)
            class ActionIdentification:
                action_request_code: str = field(
                    metadata={
                        "name": "actionRequestCode",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    }
                )
                product_details: (
                    FareMasterPricerTravelBoardSearch.TicketChangeInfo.TicketRequestedSegments.ActionIdentification.ProductDetails
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "productDetails",
                        "type": "Element",
                    },
                )

                @dataclass(kw_only=True)
                class ProductDetails:
                    flight_number: str = field(
                        metadata={
                            "name": "flightNumber",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 5,
                        }
                    )
                    booking_class: str | None = field(
                        default=None,
                        metadata={
                            "name": "bookingClass",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 2,
                        },
                    )
                    operational_suffix: str | None = field(
                        default=None,
                        metadata={
                            "name": "operationalSuffix",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )
                    modifier: list[str] = field(
                        default_factory=list,
                        metadata={
                            "type": "Element",
                            "max_occurs": 3,
                            "min_length": 1,
                            "max_length": 7,
                        },
                    )

            @dataclass(kw_only=True)
            class ConnectPointDetails:
                connection_details: list[
                    FareMasterPricerTravelBoardSearch.TicketChangeInfo.TicketRequestedSegments.ConnectPointDetails.ConnectionDetails
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "connectionDetails",
                        "type": "Element",
                        "min_occurs": 1,
                        "max_occurs": 17,
                    },
                )

                @dataclass(kw_only=True)
                class ConnectionDetails:
                    location: str = field(
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        }
                    )

    @dataclass(kw_only=True)
    class CombinationFareFamilies:
        item_ffcnumber: FareMasterPricerTravelBoardSearch.CombinationFareFamilies.ItemFfcnumber = field(
            metadata={
                "name": "itemFFCNumber",
                "type": "Element",
            }
        )
        nb_of_units: (
            FareMasterPricerTravelBoardSearch.CombinationFareFamilies.NbOfUnits
            | None
        ) = field(
            default=None,
            metadata={
                "name": "nbOfUnits",
                "type": "Element",
            },
        )
        reference_info: list[
            FareMasterPricerTravelBoardSearch.CombinationFareFamilies.ReferenceInfo
        ] = field(
            default_factory=list,
            metadata={
                "name": "referenceInfo",
                "type": "Element",
                "max_occurs": 6,
            },
        )

        @dataclass(kw_only=True)
        class ItemFfcnumber:
            item_number_id: FareMasterPricerTravelBoardSearch.CombinationFareFamilies.ItemFfcnumber.ItemNumberId = field(
                metadata={
                    "name": "itemNumberId",
                    "type": "Element",
                }
            )

            @dataclass(kw_only=True)
            class ItemNumberId:
                number: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 4,
                    },
                )
                type_value: str | None = field(
                    default=None,
                    metadata={
                        "name": "type",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                qualifier: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                responsible_agency: str | None = field(
                    default=None,
                    metadata={
                        "name": "responsibleAgency",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )

        @dataclass(kw_only=True)
        class NbOfUnits:
            unit_number_detail: list[
                FareMasterPricerTravelBoardSearch.CombinationFareFamilies.NbOfUnits.UnitNumberDetail
            ] = field(
                default_factory=list,
                metadata={
                    "name": "unitNumberDetail",
                    "type": "Element",
                    "min_occurs": 1,
                    "max_occurs": 20,
                },
            )

            @dataclass(kw_only=True)
            class UnitNumberDetail:
                number_of_units: Decimal | None = field(
                    default=None,
                    metadata={
                        "name": "numberOfUnits",
                        "type": "Element",
                    },
                )
                type_of_unit: str = field(
                    metadata={
                        "name": "typeOfUnit",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    }
                )

        @dataclass(kw_only=True)
        class ReferenceInfo:
            referencing_detail: list[
                FareMasterPricerTravelBoardSearch.CombinationFareFamilies.ReferenceInfo.ReferencingDetail
            ] = field(
                default_factory=list,
                metadata={
                    "name": "referencingDetail",
                    "type": "Element",
                    "max_occurs": 9,
                },
            )

            @dataclass(kw_only=True)
            class ReferencingDetail:
                ref_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "refQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                ref_number: Decimal = field(
                    metadata={
                        "name": "refNumber",
                        "type": "Element",
                    }
                )

    @dataclass(kw_only=True)
    class FeeOption:
        fee_type_info: FareMasterPricerTravelBoardSearch.FeeOption.FeeTypeInfo = field(
            metadata={
                "name": "feeTypeInfo",
                "type": "Element",
            }
        )
        rate_tax: (
            FareMasterPricerTravelBoardSearch.FeeOption.RateTax | None
        ) = field(
            default=None,
            metadata={
                "name": "rateTax",
                "type": "Element",
            },
        )
        fee_details: list[
            FareMasterPricerTravelBoardSearch.FeeOption.FeeDetails
        ] = field(
            default_factory=list,
            metadata={
                "name": "feeDetails",
                "type": "Element",
                "max_occurs": 99,
            },
        )

        @dataclass(kw_only=True)
        class FeeTypeInfo:
            carrier_fee_details: FareMasterPricerTravelBoardSearch.FeeOption.FeeTypeInfo.CarrierFeeDetails = field(
                metadata={
                    "name": "carrierFeeDetails",
                    "type": "Element",
                }
            )
            other_selection_details: list[
                FareMasterPricerTravelBoardSearch.FeeOption.FeeTypeInfo.OtherSelectionDetails
            ] = field(
                default_factory=list,
                metadata={
                    "name": "otherSelectionDetails",
                    "type": "Element",
                    "max_occurs": 98,
                },
            )

            @dataclass(kw_only=True)
            class CarrierFeeDetails:
                type_value: str = field(
                    metadata={
                        "name": "type",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    }
                )
                option_information: str | None = field(
                    default=None,
                    metadata={
                        "name": "optionInformation",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )

            @dataclass(kw_only=True)
            class OtherSelectionDetails:
                option: str = field(
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    }
                )
                option_information: str | None = field(
                    default=None,
                    metadata={
                        "name": "optionInformation",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 35,
                    },
                )

        @dataclass(kw_only=True)
        class RateTax:
            monetary_details: list[
                FareMasterPricerTravelBoardSearch.FeeOption.RateTax.MonetaryDetails
            ] = field(
                default_factory=list,
                metadata={
                    "name": "monetaryDetails",
                    "type": "Element",
                    "min_occurs": 1,
                    "max_occurs": 20,
                },
            )

            @dataclass(kw_only=True)
            class MonetaryDetails:
                type_qualifier: str = field(
                    metadata={
                        "name": "typeQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    }
                )
                amount: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 12,
                    },
                )
                currency: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )

        @dataclass(kw_only=True)
        class FeeDetails:
            fee_info: FareMasterPricerTravelBoardSearch.FeeOption.FeeDetails.FeeInfo = field(
                metadata={
                    "name": "feeInfo",
                    "type": "Element",
                }
            )
            associated_amounts: (
                FareMasterPricerTravelBoardSearch.FeeOption.FeeDetails.AssociatedAmounts
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "associatedAmounts",
                    "type": "Element",
                },
            )
            fee_description_grp: (
                FareMasterPricerTravelBoardSearch.FeeOption.FeeDetails.FeeDescriptionGrp
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "feeDescriptionGrp",
                    "type": "Element",
                },
            )

            @dataclass(kw_only=True)
            class FeeInfo:
                data_type_information: FareMasterPricerTravelBoardSearch.FeeOption.FeeDetails.FeeInfo.DataTypeInformation = field(
                    metadata={
                        "name": "dataTypeInformation",
                        "type": "Element",
                    }
                )
                data_information: list[
                    FareMasterPricerTravelBoardSearch.FeeOption.FeeDetails.FeeInfo.DataInformation
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "dataInformation",
                        "type": "Element",
                        "max_occurs": 99,
                    },
                )

                @dataclass(kw_only=True)
                class DataTypeInformation:
                    sub_type: str = field(
                        metadata={
                            "name": "subType",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        }
                    )
                    option: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )

                @dataclass(kw_only=True)
                class DataInformation:
                    indicator: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )

            @dataclass(kw_only=True)
            class AssociatedAmounts:
                monetary_details: list[
                    FareMasterPricerTravelBoardSearch.FeeOption.FeeDetails.AssociatedAmounts.MonetaryDetails
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "monetaryDetails",
                        "type": "Element",
                        "min_occurs": 1,
                        "max_occurs": 20,
                    },
                )

                @dataclass(kw_only=True)
                class MonetaryDetails:
                    type_qualifier: str = field(
                        metadata={
                            "name": "typeQualifier",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        }
                    )
                    amount: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 12,
                        },
                    )
                    currency: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )
                    location: str | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )

            @dataclass(kw_only=True)
            class FeeDescriptionGrp:
                item_number_info: FareMasterPricerTravelBoardSearch.FeeOption.FeeDetails.FeeDescriptionGrp.ItemNumberInfo = field(
                    metadata={
                        "name": "itemNumberInfo",
                        "type": "Element",
                    }
                )
                service_attributes_info: (
                    FareMasterPricerTravelBoardSearch.FeeOption.FeeDetails.FeeDescriptionGrp.ServiceAttributesInfo
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "serviceAttributesInfo",
                        "type": "Element",
                    },
                )
                service_description_info: (
                    FareMasterPricerTravelBoardSearch.FeeOption.FeeDetails.FeeDescriptionGrp.ServiceDescriptionInfo
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "serviceDescriptionInfo",
                        "type": "Element",
                    },
                )

                @dataclass(kw_only=True)
                class ItemNumberInfo:
                    item_number_details: FareMasterPricerTravelBoardSearch.FeeOption.FeeDetails.FeeDescriptionGrp.ItemNumberInfo.ItemNumberDetails = field(
                        metadata={
                            "name": "itemNumberDetails",
                            "type": "Element",
                        }
                    )

                    @dataclass(kw_only=True)
                    class ItemNumberDetails:
                        number: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 4,
                            },
                        )
                        type_value: str | None = field(
                            default=None,
                            metadata={
                                "name": "type",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        qualifier: str | None = field(
                            default=None,
                            metadata={
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        responsible_agency: str | None = field(
                            default=None,
                            metadata={
                                "name": "responsibleAgency",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )

                @dataclass(kw_only=True)
                class ServiceAttributesInfo:
                    attribute_qualifier: str | None = field(
                        default=None,
                        metadata={
                            "name": "attributeQualifier",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        },
                    )
                    attribute_details: list[
                        FareMasterPricerTravelBoardSearch.FeeOption.FeeDetails.FeeDescriptionGrp.ServiceAttributesInfo.AttributeDetails
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "attributeDetails",
                            "type": "Element",
                            "min_occurs": 1,
                            "max_occurs": 99,
                        },
                    )

                    @dataclass(kw_only=True)
                    class AttributeDetails:
                        attribute_type: str = field(
                            metadata={
                                "name": "attributeType",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 25,
                            }
                        )
                        attribute_description: str | None = field(
                            default=None,
                            metadata={
                                "name": "attributeDescription",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 256,
                            },
                        )

                @dataclass(kw_only=True)
                class ServiceDescriptionInfo:
                    service_requirements_info: FareMasterPricerTravelBoardSearch.FeeOption.FeeDetails.FeeDescriptionGrp.ServiceDescriptionInfo.ServiceRequirementsInfo = field(
                        metadata={
                            "name": "serviceRequirementsInfo",
                            "type": "Element",
                        }
                    )
                    seat_details: list[
                        FareMasterPricerTravelBoardSearch.FeeOption.FeeDetails.FeeDescriptionGrp.ServiceDescriptionInfo.SeatDetails
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "seatDetails",
                            "type": "Element",
                            "max_occurs": 999,
                        },
                    )

                    @dataclass(kw_only=True)
                    class ServiceRequirementsInfo:
                        service_classification: str = field(
                            metadata={
                                "name": "serviceClassification",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 4,
                            }
                        )
                        service_status: str | None = field(
                            default=None,
                            metadata={
                                "name": "serviceStatus",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        service_number_of_instances: Decimal | None = field(
                            default=None,
                            metadata={
                                "name": "serviceNumberOfInstances",
                                "type": "Element",
                            },
                        )
                        service_marketing_carrier: str | None = field(
                            default=None,
                            metadata={
                                "name": "serviceMarketingCarrier",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        service_group: str | None = field(
                            default=None,
                            metadata={
                                "name": "serviceGroup",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        service_sub_group: str | None = field(
                            default=None,
                            metadata={
                                "name": "serviceSubGroup",
                                "type": "Element",
                                "min_length": 1,
                                "max_length": 3,
                            },
                        )
                        service_free_text: list[str] = field(
                            default_factory=list,
                            metadata={
                                "name": "serviceFreeText",
                                "type": "Element",
                                "max_occurs": 99,
                                "min_length": 1,
                                "max_length": 70,
                            },
                        )

                    @dataclass(kw_only=True)
                    class SeatDetails:
                        seat_characteristics: list[str] = field(
                            default_factory=list,
                            metadata={
                                "name": "seatCharacteristics",
                                "type": "Element",
                                "max_occurs": 5,
                                "min_length": 1,
                                "max_length": 2,
                            },
                        )

    @dataclass(kw_only=True)
    class OfficeIdDetails:
        office_id_information: FareMasterPricerTravelBoardSearch.OfficeIdDetails.OfficeIdInformation = field(
            metadata={
                "name": "officeIdInformation",
                "type": "Element",
            }
        )
        nb_of_units: (
            FareMasterPricerTravelBoardSearch.OfficeIdDetails.NbOfUnits | None
        ) = field(
            default=None,
            metadata={
                "name": "nbOfUnits",
                "type": "Element",
            },
        )
        uid_option: (
            FareMasterPricerTravelBoardSearch.OfficeIdDetails.UidOption | None
        ) = field(
            default=None,
            metadata={
                "name": "uidOption",
                "type": "Element",
            },
        )
        pricing_tick_info: (
            FareMasterPricerTravelBoardSearch.OfficeIdDetails.PricingTickInfo
            | None
        ) = field(
            default=None,
            metadata={
                "name": "pricingTickInfo",
                "type": "Element",
            },
        )
        corporate_fare_info: (
            FareMasterPricerTravelBoardSearch.OfficeIdDetails.CorporateFareInfo
            | None
        ) = field(
            default=None,
            metadata={
                "name": "corporateFareInfo",
                "type": "Element",
            },
        )
        travel_flight_info: (
            FareMasterPricerTravelBoardSearch.OfficeIdDetails.TravelFlightInfo
            | None
        ) = field(
            default=None,
            metadata={
                "name": "travelFlightInfo",
                "type": "Element",
            },
        )
        airline_distribution_details: list[
            FareMasterPricerTravelBoardSearch.OfficeIdDetails.AirlineDistributionDetails
        ] = field(
            default_factory=list,
            metadata={
                "name": "airlineDistributionDetails",
                "type": "Element",
                "max_occurs": 6,
            },
        )

        @dataclass(kw_only=True)
        class OfficeIdInformation:
            office_identification: (
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.OfficeIdInformation.OfficeIdentification
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "officeIdentification",
                    "type": "Element",
                },
            )
            office_type: str | None = field(
                default=None,
                metadata={
                    "name": "officeType",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 1,
                },
            )
            office_code: str | None = field(
                default=None,
                metadata={
                    "name": "officeCode",
                    "type": "Element",
                    "min_length": 1,
                    "max_length": 30,
                },
            )

            @dataclass(kw_only=True)
            class OfficeIdentification:
                office_name: Decimal | None = field(
                    default=None,
                    metadata={
                        "name": "officeName",
                        "type": "Element",
                    },
                )
                agent_signin: str | None = field(
                    default=None,
                    metadata={
                        "name": "agentSignin",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 9,
                    },
                )
                confidential_office: str | None = field(
                    default=None,
                    metadata={
                        "name": "confidentialOffice",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 9,
                    },
                )
                other_office: str | None = field(
                    default=None,
                    metadata={
                        "name": "otherOffice",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 9,
                    },
                )

        @dataclass(kw_only=True)
        class NbOfUnits:
            unit_number_detail: list[
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.NbOfUnits.UnitNumberDetail
            ] = field(
                default_factory=list,
                metadata={
                    "name": "unitNumberDetail",
                    "type": "Element",
                    "min_occurs": 1,
                    "max_occurs": 20,
                },
            )

            @dataclass(kw_only=True)
            class UnitNumberDetail:
                number_of_units: Decimal | None = field(
                    default=None,
                    metadata={
                        "name": "numberOfUnits",
                        "type": "Element",
                    },
                )
                type_of_unit: str = field(
                    metadata={
                        "name": "typeOfUnit",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    }
                )

        @dataclass(kw_only=True)
        class UidOption:
            attribute_details: list[
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.UidOption.AttributeDetails
            ] = field(
                default_factory=list,
                metadata={
                    "name": "attributeDetails",
                    "type": "Element",
                    "min_occurs": 1,
                    "max_occurs": 20,
                },
            )

            @dataclass(kw_only=True)
            class AttributeDetails:
                attribute_type: str = field(
                    metadata={
                        "name": "attributeType",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 5,
                    }
                )
                attribute_description: str | None = field(
                    default=None,
                    metadata={
                        "name": "attributeDescription",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 20,
                    },
                )

        @dataclass(kw_only=True)
        class PricingTickInfo:
            pricing_ticketing: (
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.PricingTickInfo.PricingTicketing
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "pricingTicketing",
                    "type": "Element",
                },
            )
            ticketing_date: (
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.PricingTickInfo.TicketingDate
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "ticketingDate",
                    "type": "Element",
                },
            )
            company_id: object | None = field(
                default=None,
                metadata={
                    "name": "companyId",
                    "type": "Element",
                },
            )
            selling_point: (
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.PricingTickInfo.SellingPoint
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "sellingPoint",
                    "type": "Element",
                },
            )
            ticketing_point: (
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.PricingTickInfo.TicketingPoint
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "ticketingPoint",
                    "type": "Element",
                },
            )
            journey_origin_point: (
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.PricingTickInfo.JourneyOriginPoint
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "journeyOriginPoint",
                    "type": "Element",
                },
            )
            corporate_id: (
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.PricingTickInfo.CorporateId
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "corporateId",
                    "type": "Element",
                },
            )

            @dataclass(kw_only=True)
            class PricingTicketing:
                price_type: list[str] = field(
                    default_factory=list,
                    metadata={
                        "name": "priceType",
                        "type": "Element",
                        "min_occurs": 1,
                        "max_occurs": 50,
                        "min_length": 0,
                        "max_length": 3,
                    },
                )

            @dataclass(kw_only=True)
            class TicketingDate:
                date: str = field(
                    metadata={
                        "type": "Element",
                        "min_length": 6,
                        "max_length": 6,
                    }
                )
                rtc_date: str | None = field(
                    default=None,
                    metadata={
                        "name": "rtcDate",
                        "type": "Element",
                        "min_length": 6,
                        "max_length": 6,
                    },
                )

            @dataclass(kw_only=True)
            class SellingPoint:
                location_id: str = field(
                    metadata={
                        "name": "locationId",
                        "type": "Element",
                        "min_length": 3,
                        "max_length": 5,
                    }
                )
                country: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )

            @dataclass(kw_only=True)
            class TicketingPoint:
                location_id: str = field(
                    metadata={
                        "name": "locationId",
                        "type": "Element",
                        "min_length": 3,
                        "max_length": 5,
                    }
                )
                country: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )

            @dataclass(kw_only=True)
            class JourneyOriginPoint:
                location_id: str = field(
                    metadata={
                        "name": "locationId",
                        "type": "Element",
                        "min_length": 3,
                        "max_length": 5,
                    }
                )
                country: str | None = field(
                    default=None,
                    metadata={
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )

            @dataclass(kw_only=True)
            class CorporateId:
                arc_number: str | None = field(
                    default=None,
                    metadata={
                        "name": "arcNumber",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 12,
                    },
                )
                ersp_number: str | None = field(
                    default=None,
                    metadata={
                        "name": "erspNumber",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 12,
                    },
                )
                iata_number: str | None = field(
                    default=None,
                    metadata={
                        "name": "iataNumber",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 12,
                    },
                )

        @dataclass(kw_only=True)
        class CorporateFareInfo:
            corporate_fare_identifiers: (
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.CorporateFareInfo.CorporateFareIdentifiers
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "corporateFareIdentifiers",
                    "type": "Element",
                },
            )

            @dataclass(kw_only=True)
            class CorporateFareIdentifiers:
                fare_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "fareQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    },
                )
                identify_number: list[str] = field(
                    default_factory=list,
                    metadata={
                        "name": "identifyNumber",
                        "type": "Element",
                        "max_occurs": 20,
                        "min_length": 1,
                        "max_length": 35,
                    },
                )

        @dataclass(kw_only=True)
        class TravelFlightInfo:
            cabin_id: (
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.TravelFlightInfo.CabinId
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "cabinId",
                    "type": "Element",
                },
            )
            company_identity: list[
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.TravelFlightInfo.CompanyIdentity
            ] = field(
                default_factory=list,
                metadata={
                    "name": "companyIdentity",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )
            flight_detail: (
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.TravelFlightInfo.FlightDetail
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "flightDetail",
                    "type": "Element",
                },
            )
            inclusion_detail: list[
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.TravelFlightInfo.InclusionDetail
            ] = field(
                default_factory=list,
                metadata={
                    "name": "inclusionDetail",
                    "type": "Element",
                    "max_occurs": 20,
                },
            )
            exclusion_detail: list[
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.TravelFlightInfo.ExclusionDetail
            ] = field(
                default_factory=list,
                metadata={
                    "name": "exclusionDetail",
                    "type": "Element",
                    "max_occurs": 2,
                },
            )
            unit_number_detail: list[
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.TravelFlightInfo.UnitNumberDetail
            ] = field(
                default_factory=list,
                metadata={
                    "name": "unitNumberDetail",
                    "type": "Element",
                    "max_occurs": 9,
                },
            )

            @dataclass(kw_only=True)
            class CabinId:
                cabin_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "cabinQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 2,
                    },
                )
                cabin: list[str] = field(
                    default_factory=list,
                    metadata={
                        "type": "Element",
                        "min_occurs": 1,
                        "max_occurs": 3,
                        "min_length": 0,
                        "max_length": 1,
                    },
                )

            @dataclass(kw_only=True)
            class CompanyIdentity:
                carrier_qualifier: str = field(
                    metadata={
                        "name": "carrierQualifier",
                        "type": "Element",
                        "min_length": 0,
                        "max_length": 1,
                    }
                )
                carrier_id: list[str] = field(
                    default_factory=list,
                    metadata={
                        "name": "carrierId",
                        "type": "Element",
                        "min_occurs": 1,
                        "max_occurs": 99,
                        "min_length": 2,
                        "max_length": 3,
                    },
                )

            @dataclass(kw_only=True)
            class FlightDetail:
                flight_type: list[str] = field(
                    default_factory=list,
                    metadata={
                        "name": "flightType",
                        "type": "Element",
                        "max_occurs": 9,
                        "min_length": 1,
                        "max_length": 2,
                    },
                )

            @dataclass(kw_only=True)
            class InclusionDetail:
                inclusion_identifier: str = field(
                    metadata={
                        "name": "inclusionIdentifier",
                        "type": "Element",
                        "min_length": 0,
                        "max_length": 1,
                    }
                )
                location_id: str = field(
                    metadata={
                        "name": "locationId",
                        "type": "Element",
                        "min_length": 3,
                        "max_length": 5,
                    }
                )
                airport_city_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "airportCityQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 1,
                    },
                )

            @dataclass(kw_only=True)
            class ExclusionDetail:
                exclusion_identifier: str = field(
                    metadata={
                        "name": "exclusionIdentifier",
                        "type": "Element",
                        "min_length": 0,
                        "max_length": 1,
                    }
                )
                location_id: str = field(
                    metadata={
                        "name": "locationId",
                        "type": "Element",
                        "min_length": 3,
                        "max_length": 5,
                    }
                )
                airport_city_qualifier: str | None = field(
                    default=None,
                    metadata={
                        "name": "airportCityQualifier",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 1,
                    },
                )

            @dataclass(kw_only=True)
            class UnitNumberDetail:
                number_of_units: Decimal = field(
                    metadata={
                        "name": "numberOfUnits",
                        "type": "Element",
                    }
                )
                type_of_unit: str = field(
                    metadata={
                        "name": "typeOfUnit",
                        "type": "Element",
                        "min_length": 1,
                        "max_length": 3,
                    }
                )

        @dataclass(kw_only=True)
        class AirlineDistributionDetails:
            requested_segment_ref: FareMasterPricerTravelBoardSearch.OfficeIdDetails.AirlineDistributionDetails.RequestedSegmentRef = field(
                metadata={
                    "name": "requestedSegmentRef",
                    "type": "Element",
                }
            )
            flight_info: (
                FareMasterPricerTravelBoardSearch.OfficeIdDetails.AirlineDistributionDetails.FlightInfo
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "flightInfo",
                    "type": "Element",
                },
            )

            @dataclass(kw_only=True)
            class RequestedSegmentRef:
                seg_ref: Decimal = field(
                    metadata={
                        "name": "segRef",
                        "type": "Element",
                    }
                )
                location_forcing: list[
                    FareMasterPricerTravelBoardSearch.OfficeIdDetails.AirlineDistributionDetails.RequestedSegmentRef.LocationForcing
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "locationForcing",
                        "type": "Element",
                        "max_occurs": 2,
                    },
                )

                @dataclass(kw_only=True)
                class LocationForcing:
                    airport_city_qualifier: str = field(
                        metadata={
                            "name": "airportCityQualifier",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 1,
                        }
                    )
                    segment_number: Decimal = field(
                        metadata={
                            "name": "segmentNumber",
                            "type": "Element",
                        }
                    )

            @dataclass(kw_only=True)
            class FlightInfo:
                cabin_id: (
                    FareMasterPricerTravelBoardSearch.OfficeIdDetails.AirlineDistributionDetails.FlightInfo.CabinId
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "cabinId",
                        "type": "Element",
                    },
                )
                company_identity: list[
                    FareMasterPricerTravelBoardSearch.OfficeIdDetails.AirlineDistributionDetails.FlightInfo.CompanyIdentity
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "companyIdentity",
                        "type": "Element",
                        "max_occurs": 20,
                    },
                )
                flight_detail: (
                    FareMasterPricerTravelBoardSearch.OfficeIdDetails.AirlineDistributionDetails.FlightInfo.FlightDetail
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "flightDetail",
                        "type": "Element",
                    },
                )
                inclusion_detail: list[
                    FareMasterPricerTravelBoardSearch.OfficeIdDetails.AirlineDistributionDetails.FlightInfo.InclusionDetail
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "inclusionDetail",
                        "type": "Element",
                        "max_occurs": 20,
                    },
                )
                exclusion_detail: list[
                    FareMasterPricerTravelBoardSearch.OfficeIdDetails.AirlineDistributionDetails.FlightInfo.ExclusionDetail
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "exclusionDetail",
                        "type": "Element",
                        "max_occurs": 2,
                    },
                )
                unit_number_detail: list[
                    FareMasterPricerTravelBoardSearch.OfficeIdDetails.AirlineDistributionDetails.FlightInfo.UnitNumberDetail
                ] = field(
                    default_factory=list,
                    metadata={
                        "name": "unitNumberDetail",
                        "type": "Element",
                        "max_occurs": 9,
                    },
                )

                @dataclass(kw_only=True)
                class CabinId:
                    cabin_qualifier: str | None = field(
                        default=None,
                        metadata={
                            "name": "cabinQualifier",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 2,
                        },
                    )
                    cabin: list[str] = field(
                        default_factory=list,
                        metadata={
                            "type": "Element",
                            "min_occurs": 1,
                            "max_occurs": 3,
                            "min_length": 0,
                            "max_length": 1,
                        },
                    )

                @dataclass(kw_only=True)
                class CompanyIdentity:
                    carrier_qualifier: str = field(
                        metadata={
                            "name": "carrierQualifier",
                            "type": "Element",
                            "min_length": 0,
                            "max_length": 1,
                        }
                    )
                    carrier_id: list[str] = field(
                        default_factory=list,
                        metadata={
                            "name": "carrierId",
                            "type": "Element",
                            "min_occurs": 1,
                            "max_occurs": 99,
                            "min_length": 2,
                            "max_length": 3,
                        },
                    )

                @dataclass(kw_only=True)
                class FlightDetail:
                    flight_type: list[str] = field(
                        default_factory=list,
                        metadata={
                            "name": "flightType",
                            "type": "Element",
                            "max_occurs": 9,
                            "min_length": 1,
                            "max_length": 2,
                        },
                    )

                @dataclass(kw_only=True)
                class InclusionDetail:
                    inclusion_identifier: str = field(
                        metadata={
                            "name": "inclusionIdentifier",
                            "type": "Element",
                            "min_length": 0,
                            "max_length": 1,
                        }
                    )
                    location_id: str = field(
                        metadata={
                            "name": "locationId",
                            "type": "Element",
                            "min_length": 3,
                            "max_length": 5,
                        }
                    )
                    airport_city_qualifier: str | None = field(
                        default=None,
                        metadata={
                            "name": "airportCityQualifier",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 1,
                        },
                    )

                @dataclass(kw_only=True)
                class ExclusionDetail:
                    exclusion_identifier: str = field(
                        metadata={
                            "name": "exclusionIdentifier",
                            "type": "Element",
                            "min_length": 0,
                            "max_length": 1,
                        }
                    )
                    location_id: str = field(
                        metadata={
                            "name": "locationId",
                            "type": "Element",
                            "min_length": 3,
                            "max_length": 5,
                        }
                    )
                    airport_city_qualifier: str | None = field(
                        default=None,
                        metadata={
                            "name": "airportCityQualifier",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 1,
                        },
                    )

                @dataclass(kw_only=True)
                class UnitNumberDetail:
                    number_of_units: Decimal = field(
                        metadata={
                            "name": "numberOfUnits",
                            "type": "Element",
                        }
                    )
                    type_of_unit: str = field(
                        metadata={
                            "name": "typeOfUnit",
                            "type": "Element",
                            "min_length": 1,
                            "max_length": 3,
                        }
                    )
