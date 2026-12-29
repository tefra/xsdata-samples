from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class LogicalOperationEnumeration(StrEnum):
    """
    Allowed values for logical operations.

    See https://en.wikipedia.org/wiki/Logic_gate.

    Attributes:
        AND: Successive elements are logically ANDed together;
            comparison must satisfy all specified values.
        OR: Successive elements are logically ORed together; comparison
            must satisfy at least one specified value.
        NOT: Specified elements must be different from the given value.
            If the number of specified elements is equal to 1, the
            function negates it. If the number of specified elements >
            1, this operator is equal to the NOR operator
        XOR: Successive elements are logically ORed together; comparison
            must satisfy only one specified value.
        NAND: Successive elements are logically ANDed together;
            comparison must satisfy all specified values. The result is
            then negated. +v1.2.2
        NOR: Successive elements are logically ORed together; comparison
            must satisfy at least one specified value. The result is
            then negated. +v1.2.2
        XNOR: Successive elements are logically ORed together;
            comparison must satisfy only one specified value. The result
            is then negated. +v1.2.2
    """

    AND = "AND"
    OR = "OR"
    NOT = "NOT"
    XOR = "XOR"
    NAND = "NAND"
    NOR = "NOR"
    XNOR = "XNOR"
