from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate

from sabre.models.apply_resident_discount_type import ApplyResidentDiscountType
from sabre.models.company_name_type import CompanyNameType
from sabre.models.customer_type_value import CustomerTypeValue
from sabre.models.passenger_status_type import PassengerStatusType
from sabre.models.point_of_sale_override_type import PointOfSaleOverrideType
from sabre.models.point_of_ticketing_override_type import (
    PointOfTicketingOverrideType,
)
from sabre.models.request_pricing_source_type import RequestPricingSourceType

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class PriceRequestInformationType:
    """
    Identify pricing source, if negotiated fares are requested and if it is
    a reprice request.

    Attributes:
        negotiated_fare_code:
        account_code:
        tpa_extensions: Additional elements and attributes to be
            included if required, per Trading Partner Agreement (TPA).
        fare_qualifier: Fare Type is specific to a specific fare and
            this is a request for a set of fares based on these
            qualifiers.
        negotiated_fares_only: If set to true then returned fares need
            to match requested AcccountCode/CorpID on all fare
            components
        currency_code: Type of funds preferred for reviewing monetary
            values, in ISO 4217 codes.
        pricing_source: It can be used to indicate whether the fare is
            public or private.
        reprice:
        process_thru_fares_only: Activates processing of thru fares
            only.
        purchase_date: Specify purchase date. Fares returned will be
            based on the purchase date.
        purchase_time: Specify purchase time. Fares returned will be
            based on the purchase time.
        net_fares_used: Set to true when exchange ticket uses net fare.
    """

    negotiated_fare_code: list[
        PriceRequestInformationType.NegotiatedFareCode
    ] = field(
        default_factory=list,
        metadata={
            "name": "NegotiatedFareCode",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    account_code: list[PriceRequestInformationType.AccountCode] = field(
        default_factory=list,
        metadata={
            "name": "AccountCode",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    tpa_extensions: PriceRequestInformationType.TpaExtensions | None = field(
        default=None,
        metadata={
            "name": "TPA_Extensions",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    fare_qualifier: str | bool | None = field(
        default=None,
        metadata={
            "name": "FareQualifier",
            "type": "Attribute",
        },
    )
    negotiated_fares_only: bool | None = field(
        default=None,
        metadata={
            "name": "NegotiatedFaresOnly",
            "type": "Attribute",
        },
    )
    currency_code: str | None = field(
        default=None,
        metadata={
            "name": "CurrencyCode",
            "type": "Attribute",
            "pattern": r"^(?:[a-zA-Z]{3})$",
        },
    )
    pricing_source: RequestPricingSourceType | None = field(
        default=None,
        metadata={
            "name": "PricingSource",
            "type": "Attribute",
        },
    )
    reprice: bool | None = field(
        default=None,
        metadata={
            "name": "Reprice",
            "type": "Attribute",
        },
    )
    process_thru_fares_only: bool | None = field(
        default=None,
        metadata={
            "name": "ProcessThruFaresOnly",
            "type": "Attribute",
        },
    )
    purchase_date: XmlDate | None = field(
        default=None,
        metadata={
            "name": "PurchaseDate",
            "type": "Attribute",
        },
    )
    purchase_time: str | None = field(
        default=None,
        metadata={
            "name": "PurchaseTime",
            "type": "Attribute",
        },
    )
    net_fares_used: bool | None = field(
        default=None,
        metadata={
            "name": "NetFaresUsed",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class TpaExtensions:
        """
        Attributes:
            public_fare: This element finds only public fares.
            private_fare: This element finds only private fares.
            iatafare: This element finds only IATA fares.
            web_fare:
            priority: This element governs how flights are returned. A
                user can uses a priority of 1-4 to make this
                determination.
            indicators: This element restricts fares which can be
                returned in response. If a customer passes this element,
                all its children should be specified.
            promo_id: Promotional Identifier - a string which identifies
                a promotion, possibly giving a discount prices etc.
            customer_type:
            multiple_traveler_groups: This element governs how flights
                are returned when multiple passenger groups are
                requested.
            branded_fare_indicators:
            passenger_status:
            point_of_sale_override: Will return the fares available for
                specified point of sale and priced in this point of sale
                currency. Currency is overriden by
                PriceRequestInformation@CurrencyCode.
            point_of_ticketing_override:
            apply_resident_discount: Apply resident discount in CLFE
            eticketable_override:
            currency:
            use_reduced_constructions: Use reduced constructions (simple
                fare paths with restrictions on the number of fare
                components).
            obfees:
            fare_breaks_at_legs: Force fare breaks at leg points if
                split taxes by leg requested. By default set to true.
            fare_adjustment: Capability to specify Plus-Up and Discount
                Amount and Percentage.
        """

        public_fare: (
            PriceRequestInformationType.TpaExtensions.PublicFare | None
        ) = field(
            default=None,
            metadata={
                "name": "PublicFare",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        private_fare: (
            PriceRequestInformationType.TpaExtensions.PrivateFare | None
        ) = field(
            default=None,
            metadata={
                "name": "PrivateFare",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        iatafare: PriceRequestInformationType.TpaExtensions.Iatafare | None = (
            field(
                default=None,
                metadata={
                    "name": "IATAFare",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                },
            )
        )
        web_fare: PriceRequestInformationType.TpaExtensions.WebFare | None = (
            field(
                default=None,
                metadata={
                    "name": "WebFare",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                },
            )
        )
        priority: PriceRequestInformationType.TpaExtensions.Priority | None = (
            field(
                default=None,
                metadata={
                    "name": "Priority",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                },
            )
        )
        indicators: (
            PriceRequestInformationType.TpaExtensions.Indicators | None
        ) = field(
            default=None,
            metadata={
                "name": "Indicators",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        promo_id: str | None = field(
            default=None,
            metadata={
                "name": "PromoID",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        customer_type: (
            PriceRequestInformationType.TpaExtensions.CustomerType | None
        ) = field(
            default=None,
            metadata={
                "name": "CustomerType",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        multiple_traveler_groups: (
            PriceRequestInformationType.TpaExtensions.MultipleTravelerGroups
            | None
        ) = field(
            default=None,
            metadata={
                "name": "MultipleTravelerGroups",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        branded_fare_indicators: (
            PriceRequestInformationType.TpaExtensions.BrandedFareIndicators
            | None
        ) = field(
            default=None,
            metadata={
                "name": "BrandedFareIndicators",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        passenger_status: (
            PriceRequestInformationType.TpaExtensions.PassengerStatus | None
        ) = field(
            default=None,
            metadata={
                "name": "PassengerStatus",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        point_of_sale_override: PointOfSaleOverrideType | None = field(
            default=None,
            metadata={
                "name": "PointOfSaleOverride",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        point_of_ticketing_override: PointOfTicketingOverrideType | None = (
            field(
                default=None,
                metadata={
                    "name": "PointOfTicketingOverride",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                },
            )
        )
        apply_resident_discount: ApplyResidentDiscountType | None = field(
            default=None,
            metadata={
                "name": "ApplyResidentDiscount",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        eticketable_override: (
            PriceRequestInformationType.TpaExtensions.EticketableOverride
            | None
        ) = field(
            default=None,
            metadata={
                "name": "ETicketableOverride",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        currency: PriceRequestInformationType.TpaExtensions.Currency | None = (
            field(
                default=None,
                metadata={
                    "name": "Currency",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                },
            )
        )
        use_reduced_constructions: (
            PriceRequestInformationType.TpaExtensions.UseReducedConstructions
            | None
        ) = field(
            default=None,
            metadata={
                "name": "UseReducedConstructions",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        obfees: PriceRequestInformationType.TpaExtensions.Obfees | None = (
            field(
                default=None,
                metadata={
                    "name": "OBFees",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                },
            )
        )
        fare_breaks_at_legs: (
            PriceRequestInformationType.TpaExtensions.FareBreaksAtLegs | None
        ) = field(
            default=None,
            metadata={
                "name": "FareBreaksAtLegs",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )
        fare_adjustment: (
            PriceRequestInformationType.TpaExtensions.FareAdjustment | None
        ) = field(
            default=None,
            metadata={
                "name": "FareAdjustment",
                "type": "Element",
                "namespace": "http://www.opentravel.org/OTA/2003/05",
            },
        )

        @dataclass(kw_only=True)
        class PublicFare:
            ind: bool = field(
                default=False,
                metadata={
                    "name": "Ind",
                    "type": "Attribute",
                },
            )

        @dataclass(kw_only=True)
        class PrivateFare:
            ind: bool = field(
                default=False,
                metadata={
                    "name": "Ind",
                    "type": "Attribute",
                },
            )

        @dataclass(kw_only=True)
        class Iatafare:
            ind: bool = field(
                default=False,
                metadata={
                    "name": "Ind",
                    "type": "Attribute",
                },
            )

        @dataclass(kw_only=True)
        class WebFare:
            """
            Attributes:
                ind: Web fare
            """

            ind: bool | None = field(
                default=None,
                metadata={
                    "name": "Ind",
                    "type": "Attribute",
                },
            )

        @dataclass(kw_only=True)
        class Priority:
            price: PriceRequestInformationType.TpaExtensions.Priority.Price = (
                field(
                    metadata={
                        "name": "Price",
                        "type": "Element",
                        "namespace": "http://www.opentravel.org/OTA/2003/05",
                    }
                )
            )
            direct_flights: PriceRequestInformationType.TpaExtensions.Priority.DirectFlights = field(
                metadata={
                    "name": "DirectFlights",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                }
            )
            time: PriceRequestInformationType.TpaExtensions.Priority.Time = (
                field(
                    metadata={
                        "name": "Time",
                        "type": "Element",
                        "namespace": "http://www.opentravel.org/OTA/2003/05",
                    }
                )
            )
            vendor: PriceRequestInformationType.TpaExtensions.Priority.Vendor = field(
                metadata={
                    "name": "Vendor",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                }
            )

            @dataclass(kw_only=True)
            class Price:
                priority: int = field(
                    metadata={
                        "name": "Priority",
                        "type": "Attribute",
                        "min_inclusive": 1,
                        "max_inclusive": 4,
                    }
                )

            @dataclass(kw_only=True)
            class DirectFlights:
                priority: int = field(
                    metadata={
                        "name": "Priority",
                        "type": "Attribute",
                        "min_inclusive": 1,
                        "max_inclusive": 4,
                    }
                )

            @dataclass(kw_only=True)
            class Time:
                priority: int = field(
                    metadata={
                        "name": "Priority",
                        "type": "Attribute",
                        "min_inclusive": 1,
                        "max_inclusive": 4,
                    }
                )

            @dataclass(kw_only=True)
            class Vendor:
                priority: int = field(
                    metadata={
                        "name": "Priority",
                        "type": "Attribute",
                        "min_inclusive": 1,
                        "max_inclusive": 4,
                    }
                )

        @dataclass(kw_only=True)
        class Indicators:
            """
            Attributes:
                retain_fare: Currently must be set to true.
                min_max_stay: If set to true, fares that have a min/max
                    stay can be included in the responses. If set to
                    false, then no fares that include a min/max stay
                    requirement will be included in the response.
                refund_penalty: If set to true, fares that have a refund
                    penalty can be included in the responses. If set to
                    false, then no fares that include a refund penalty
                    requirement will be included in the response.
                res_ticketing: If set to true, fares that have a
                    reservation/ticketing can be included in the
                    responses. If set to false, then no fares that
                    include reservation/ticketing requirement will be
                    included in the response.
                travel_policy: This element is currently ignored whether
                    it is true or false.
            """

            retain_fare: (
                PriceRequestInformationType.TpaExtensions.Indicators.RetainFare
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "RetainFare",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                },
            )
            min_max_stay: (
                PriceRequestInformationType.TpaExtensions.Indicators.MinMaxStay
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "MinMaxStay",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                },
            )
            refund_penalty: (
                PriceRequestInformationType.TpaExtensions.Indicators.RefundPenalty
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "RefundPenalty",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                },
            )
            res_ticketing: (
                PriceRequestInformationType.TpaExtensions.Indicators.ResTicketing
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "ResTicketing",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                },
            )
            travel_policy: (
                PriceRequestInformationType.TpaExtensions.Indicators.TravelPolicy
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "TravelPolicy",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                },
            )

            @dataclass(kw_only=True)
            class RetainFare:
                ind: bool = field(
                    metadata={
                        "name": "Ind",
                        "type": "Attribute",
                    }
                )

            @dataclass(kw_only=True)
            class MinMaxStay:
                ind: bool = field(
                    metadata={
                        "name": "Ind",
                        "type": "Attribute",
                    }
                )

            @dataclass(kw_only=True)
            class RefundPenalty:
                ind: bool = field(
                    metadata={
                        "name": "Ind",
                        "type": "Attribute",
                    }
                )

            @dataclass(kw_only=True)
            class ResTicketing:
                ind: bool = field(
                    metadata={
                        "name": "Ind",
                        "type": "Attribute",
                    }
                )

            @dataclass(kw_only=True)
            class TravelPolicy:
                ind: bool = field(
                    metadata={
                        "name": "Ind",
                        "type": "Attribute",
                    }
                )

        @dataclass(kw_only=True)
        class CustomerType:
            value: CustomerTypeValue = field(
                metadata={
                    "name": "Value",
                    "type": "Attribute",
                }
            )

        @dataclass(kw_only=True)
        class MultipleTravelerGroups:
            """
            Attributes:
                itineraries_per_group: Indicates desired number of
                    itineraries to be returned in each passenger group
                    at beggining of response.
            """

            itineraries_per_group: int | None = field(
                default=None,
                metadata={
                    "name": "ItinerariesPerGroup",
                    "type": "Attribute",
                    "min_inclusive": 1,
                    "max_inclusive": 99,
                },
            )

        @dataclass(kw_only=True)
        class BrandedFareIndicators:
            """
            Attributes:
                return_cheapest_unbranded_fare:
                single_branded_fare: Return single brand option per itin
                multiple_branded_fares: Return multiple brand options
                    per itin
            """

            return_cheapest_unbranded_fare: (
                PriceRequestInformationType.TpaExtensions.BrandedFareIndicators.ReturnCheapestUnbrandedFare
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "ReturnCheapestUnbrandedFare",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                },
            )
            single_branded_fare: bool | None = field(
                default=None,
                metadata={
                    "name": "SingleBrandedFare",
                    "type": "Attribute",
                },
            )
            multiple_branded_fares: bool | None = field(
                default=None,
                metadata={
                    "name": "MultipleBrandedFares",
                    "type": "Attribute",
                },
            )

            @dataclass(kw_only=True)
            class ReturnCheapestUnbrandedFare:
                """
                Attributes:
                    ind: Indicator to turn on or off return of cheapest
                        unbranded fare referred as "catch all" fare for
                        the branded carriers from the branded fares
                        service.
                """

                ind: bool = field(
                    metadata={
                        "name": "Ind",
                        "type": "Attribute",
                    }
                )

        @dataclass(kw_only=True)
        class PassengerStatus:
            state_code: str | None = field(
                default=None,
                metadata={
                    "name": "StateCode",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                    "min_length": 2,
                    "max_length": 8,
                },
            )
            country_code: str | None = field(
                default=None,
                metadata={
                    "name": "CountryCode",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                    "pattern": r"^(?:[a-zA-Z]{2})$",
                },
            )
            city_code: str | None = field(
                default=None,
                metadata={
                    "name": "CityCode",
                    "type": "Element",
                    "namespace": "http://www.opentravel.org/OTA/2003/05",
                    "pattern": r"^(?:[a-zA-Z]{3})$",
                },
            )
            type_value: PassengerStatusType = field(
                metadata={
                    "name": "Type",
                    "type": "Attribute",
                }
            )

        @dataclass(kw_only=True)
        class EticketableOverride:
            """
            Attributes:
                value: ETicketable override
            """

            value: bool | None = field(
                default=None,
                metadata={
                    "name": "Value",
                    "type": "Attribute",
                },
            )

        @dataclass(kw_only=True)
        class Currency:
            """
            Attributes:
                dual: Dual currency
                moverride: M override
            """

            dual: str | None = field(
                default=None,
                metadata={
                    "name": "Dual",
                    "type": "Attribute",
                    "pattern": r"^(?:[a-zA-Z]{3})$",
                },
            )
            moverride: bool | None = field(
                default=None,
                metadata={
                    "name": "MOverride",
                    "type": "Attribute",
                },
            )

        @dataclass(kw_only=True)
        class UseReducedConstructions:
            ind: bool | None = field(
                default=None,
                metadata={
                    "name": "Ind",
                    "type": "Attribute",
                },
            )

        @dataclass(kw_only=True)
        class Obfees:
            """
            Attributes:
                rtype: Indicator Returning R-Type OB Fees
                ttype: Indicator Returning T-Type OB Fees
            """

            rtype: bool | None = field(
                default=None,
                metadata={
                    "name": "RType",
                    "type": "Attribute",
                },
            )
            ttype: bool | None = field(
                default=None,
                metadata={
                    "name": "TType",
                    "type": "Attribute",
                },
            )

        @dataclass(kw_only=True)
        class FareBreaksAtLegs:
            ind: bool | None = field(
                default=None,
                metadata={
                    "name": "Ind",
                    "type": "Attribute",
                },
            )

        @dataclass(kw_only=True)
        class FareAdjustment:
            """
            Attributes:
                value: Adjustment Value, can be positive or negative,
                    number or percentage
                currency: Currency of Adjustment's Value
            """

            value: str = field(
                metadata={
                    "name": "Value",
                    "type": "Attribute",
                    "pattern": r"^(?:(\+|-)?([0-9]+(\.[0-9]*)?|\.[0-9]+)%?)$",
                }
            )
            currency: str | None = field(
                default=None,
                metadata={
                    "name": "Currency",
                    "type": "Attribute",
                    "pattern": r"^(?:[a-zA-Z]{3})$",
                },
            )

    @dataclass(kw_only=True)
    class NegotiatedFareCode:
        """
        Attributes:
            code: Any code used to specify an item, for example, type of
                traveler, service code, room amenity, etc.
            code_context: Identifies the source authority for the code.
            uri: Identifies the location of the code table
            quantity: Used to define a quantity of an associated element
                or attribute.
            secondary_code: An additional attribute to allow flexibility
                for particular organizations who require an additional
                code.
            supplier_code: An additional attribute to allow flexibility
                for particular organizations who require an additional
                supplier code.
            content:
        """

        code: str | None = field(
            default=None,
            metadata={
                "name": "Code",
                "type": "Attribute",
                "pattern": r"^(?:[A-Za-z]{3}[0-9]{2})$",
            },
        )
        code_context: str | None = field(
            default=None,
            metadata={
                "name": "CodeContext",
                "type": "Attribute",
                "min_length": 1,
                "max_length": 32,
            },
        )
        uri: str | None = field(
            default=None,
            metadata={
                "name": "URI",
                "type": "Attribute",
            },
        )
        quantity: int | None = field(
            default=None,
            metadata={
                "name": "Quantity",
                "type": "Attribute",
                "min_inclusive": 1,
                "max_inclusive": 999,
            },
        )
        secondary_code: str | None = field(
            default=None,
            metadata={
                "name": "SecondaryCode",
                "type": "Attribute",
                "min_length": 1,
                "max_length": 16,
            },
        )
        supplier_code: str | None = field(
            default=None,
            metadata={
                "name": "SupplierCode",
                "type": "Attribute",
                "min_length": 1,
                "max_length": 16,
            },
        )
        content: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
                "mixed": True,
                "choices": (
                    {
                        "name": "Supplier",
                        "type": CompanyNameType,
                        "namespace": "http://www.opentravel.org/OTA/2003/05",
                    },
                    {
                        "name": "TPA_Extensions",
                        "type": str,
                        "namespace": "http://www.opentravel.org/OTA/2003/05",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class AccountCode:
        code: str = field(
            metadata={
                "name": "Code",
                "type": "Attribute",
                "min_length": 1,
                "max_length": 20,
            }
        )
