from __future__ import annotations

from dataclasses import dataclass, field

from .firewall_action_enum import FirewallActionEnum
from .firewall_rule_subtypes_enum import FirewallRuleSubtypesEnum
from .ref import Ref

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class FirewallRuleProps:
    """
    Firewall rule that is defined by an action that is performed if the
    referenced pattern matches.

    :ivar action: Action that is performed by the firewall if the
        matchingRule is fulfilled.
    :ivar matching_egress_rule_refs: This element defines an egress rule
        expression against which the network traffic is matched.
    :ivar matching_ingress_rule_refs: This element defines an ingress
        rule expression against which the network traffic is matched.
    :ivar matching_rule_refs: This element defines a rule expression
        against which the network traffic is matched.
    :ivar s: Checksum calculated by the user's tool environment for an
        ArObject. May be used in an own tool environment to determine if
        an ArObject has changed. The checksum has no semantic meaning
        for an AUTOSAR model and there is no requirement for AUTOSAR
        tools to manage the checksum.
    :ivar t: Timestamp calculated by the user's tool environment for an
        ArObject. May be used in an own tool environment to determine
        the last change of an ArObject. The timestamp has no semantic
        meaning for an AUTOSAR model and there is no requirement for
        AUTOSAR tools to manage the timestamp.
    """

    class Meta:
        name = "FIREWALL-RULE-PROPS"

    action: FirewallActionEnum | None = field(
        default=None,
        metadata={
            "name": "ACTION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    matching_egress_rule_refs: (
        FirewallRuleProps.MatchingEgressRuleRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "MATCHING-EGRESS-RULE-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    matching_ingress_rule_refs: (
        FirewallRuleProps.MatchingIngressRuleRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "MATCHING-INGRESS-RULE-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    matching_rule_refs: FirewallRuleProps.MatchingRuleRefs | None = field(
        default=None,
        metadata={
            "name": "MATCHING-RULE-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    s: str | None = field(
        default=None,
        metadata={
            "name": "S",
            "type": "Attribute",
        },
    )
    t: str | None = field(
        default=None,
        metadata={
            "name": "T",
            "type": "Attribute",
            "pattern": r"^(?:([0-9]{4}-[0-9]{2}-[0-9]{2})(T[0-9]{2}:[0-9]{2}:[0-9]{2}(Z|([+\-][0-9]{2}:[0-9]{2})))?)$",
        },
    )

    @dataclass(kw_only=True)
    class MatchingEgressRuleRefs:
        matching_egress_rule_ref: list[
            FirewallRuleProps.MatchingEgressRuleRefs.MatchingEgressRuleRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "MATCHING-EGRESS-RULE-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class MatchingEgressRuleRef(Ref):
            dest: FirewallRuleSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class MatchingIngressRuleRefs:
        matching_ingress_rule_ref: list[
            FirewallRuleProps.MatchingIngressRuleRefs.MatchingIngressRuleRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "MATCHING-INGRESS-RULE-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class MatchingIngressRuleRef(Ref):
            dest: FirewallRuleSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class MatchingRuleRefs:
        matching_rule_ref: list[
            FirewallRuleProps.MatchingRuleRefs.MatchingRuleRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "MATCHING-RULE-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class MatchingRuleRef(Ref):
            dest: FirewallRuleSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )
