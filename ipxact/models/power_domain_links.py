from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.string_expression import StringExpression

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class PowerDomainLinks:
    """
    :ivar power_domain_link: A power domain link to one external power
        domain and one or more internal power domains.
    """

    class Meta:
        name = "powerDomainLinks"
        namespace = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"

    power_domain_link: list[PowerDomainLinks.PowerDomainLink] = field(
        default_factory=list,
        metadata={
            "name": "powerDomainLink",
            "type": "Element",
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class PowerDomainLink:
        """
        :ivar external_power_domain_reference: Reference to a power
            domain defined on the top component.
        :ivar internal_power_domain_reference: Reference to a power
            domain defined on an instance
        :ivar id:
        """

        external_power_domain_reference: StringExpression = field(
            metadata={
                "name": "externalPowerDomainReference",
                "type": "Element",
            }
        )
        internal_power_domain_reference: list[
            PowerDomainLinks.PowerDomainLink.InternalPowerDomainReference
        ] = field(
            default_factory=list,
            metadata={
                "name": "internalPowerDomainReference",
                "type": "Element",
                "min_occurs": 1,
            },
        )
        id: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.w3.org/XML/1998/namespace",
                "id": True,
            },
        )

        @dataclass(kw_only=True)
        class InternalPowerDomainReference:
            value: str = field()
            id: str | None = field(
                default=None,
                metadata={
                    "type": "Attribute",
                    "namespace": "http://www.w3.org/XML/1998/namespace",
                    "id": True,
                },
            )
