from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal

from .connection_ref_structure import ConnectionRefStructure
from .fare_basis_enumeration import FareBasisEnumeration
from .fare_points_in_pattern_rel_structure import (
    FarePointsInPatternRelStructure,
)
from .journey_pattern_refs_rel_structure import JourneyPatternRefsRelStructure
from .multilingual_string import MultilingualString
from .priceable_object_version_structure import PriceableObjectVersionStructure
from .private_code import PrivateCode
from .routing_type_enumeration import RoutingTypeEnumeration
from .series_constraint_prices_rel_structure import (
    SeriesConstraintPricesRelStructure,
)
from .series_constraint_refs_rel_structure import (
    SeriesConstraintRefsRelStructure,
)
from .series_type_enumeration import SeriesTypeEnumeration
from .zones_in_series_rel_structure import ZonesInSeriesRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SeriesConstraintVersionStructure(PriceableObjectVersionStructure):
    """
    Type for SERIES CONSTRAINT.

    Attributes:
        private_code: DEPRECATED - use privateCodes. -v2.0
        itinerary: String to use to represent Itinerary.
        symbol_marking_usual_route: Symbol to use to mark normal route.
        series_type: Classification of SERIES CONSTRAINT. Default is
            station to station.
        routing_type: Whether this is a direct i.e. no changes required
            point to point or indirect.
        fare_basis: Preferred basis for calculating fares for this
            series.
        first_class_distance: Distance r calculation of First Class
            fares.
        second_class_distance: Distance r calculation of Second Class
            fares.
        discrete: Whether SERIES CONSTRAINT can only be used by itself,
            or whether it can be used in a chain of series.
        from_connection_ref: Start CONNECTION link for SERIES
            CONSTRAINT.
        to_connection_ref: End CONNECTION link for SERIES CONSTRAINT.
        fare_points_in_pattern: FARE POINTs IN PATTERN in the SERIES
            CONSTRAINT.
        zones_in_series: ZONES IN SERIES series limiting the SERIES
            CONSTRAINT. +v2.0
        journey_patterns: JourneyPatternsequivalent to the series.
        prices: Prices for the SERIES CONSTRAINTs (Needed for TAP TSI)
        replaces: Replaces the specified SERIES CONSTRAINTs (Needed for
            TAP TSI)
        order: relative number of series for same OD pair (TAP Route
            number) -v2.0
    """

    class Meta:
        name = "SeriesConstraint_VersionStructure"

    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    itinerary: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Itinerary",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    symbol_marking_usual_route: str | None = field(
        default=None,
        metadata={
            "name": "SymbolMarkingUsualRoute",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    series_type: SeriesTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "SeriesType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "stationToStation",
        },
    )
    routing_type: RoutingTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "RoutingType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "both",
        },
    )
    fare_basis: FareBasisEnumeration | None = field(
        default=None,
        metadata={
            "name": "FareBasis",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "route",
        },
    )
    first_class_distance: Decimal | None = field(
        default=None,
        metadata={
            "name": "FirstClassDistance",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    second_class_distance: Decimal | None = field(
        default=None,
        metadata={
            "name": "SecondClassDistance",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    discrete: bool | None = field(
        default=None,
        metadata={
            "name": "Discrete",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    from_connection_ref: ConnectionRefStructure | None = field(
        default=None,
        metadata={
            "name": "FromConnectionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    to_connection_ref: ConnectionRefStructure | None = field(
        default=None,
        metadata={
            "name": "ToConnectionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fare_points_in_pattern: Sequence[FarePointsInPatternRelStructure] = field(
        default_factory=list,
        metadata={
            "name": "farePointsInPattern",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    zones_in_series: Sequence[ZonesInSeriesRelStructure] = field(
        default_factory=list,
        metadata={
            "name": "zonesInSeries",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    journey_patterns: JourneyPatternRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "journeyPatterns",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    prices: Sequence[SeriesConstraintPricesRelStructure] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    replaces: Sequence[SeriesConstraintRefsRelStructure] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
