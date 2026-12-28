from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.w3.pkg_1998.math.math_ml.common_pres_att_mathbackground import (
    CommonPresAttMathbackground,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.deprecated_token_att_background import (
    DeprecatedTokenAttBackground,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.deprecated_token_att_fontstyle import (
    DeprecatedTokenAttFontstyle,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.deprecated_token_att_fontweight import (
    DeprecatedTokenAttFontweight,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mspace_attributes_indentalign import (
    MspaceAttributesIndentalign,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mspace_attributes_indentalignfirst import (
    MspaceAttributesIndentalignfirst,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mspace_attributes_indentalignlast import (
    MspaceAttributesIndentalignlast,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mspace_attributes_indentshiftfirst import (
    MspaceAttributesIndentshiftfirst,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mspace_attributes_indentshiftlast import (
    MspaceAttributesIndentshiftlast,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mspace_attributes_linebreak import (
    MspaceAttributesLinebreak,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.token_att_dir import (
    TokenAttDir,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.token_att_mathsize import (
    TokenAttMathsize,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.token_att_mathvariant import (
    TokenAttMathvariant,
)

__NAMESPACE__ = "http://www.w3.org/1998/Math/MathML"


@dataclass(kw_only=True)
class Mspace:
    class Meta:
        name = "mspace"
        namespace = "http://www.w3.org/1998/Math/MathML"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    xref: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    class_value: list[str] = field(
        default_factory=list,
        metadata={
            "name": "class",
            "type": "Attribute",
            "tokens": True,
        },
    )
    style: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    other: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )
    mathcolor: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?)|[aA][qQ][uU][aA]|[bB][lL][aA][cC][kK]|[bB][lL][uU][eE]|[fF][uU][cC][hH][sS][iI][aA]|[gG][rR][aA][yY]|[gG][rR][eE][eE][nN]|[lL][iI][mM][eE]|[mM][aA][rR][oO][oO][nN]|[nN][aA][vV][yY]|[oO][lL][iI][vV][eE]|[pP][uU][rR][pP][lL][eE]|[rR][eE][dD]|[sS][iI][lL][vV][eE][rR]|[tT][eE][aA][lL]|[wW][hH][iI][tT][eE]|[yY][eE][lL][lL][oO][wW])[\t\n\r ]*)$",
        },
    )
    mathbackground: str | CommonPresAttMathbackground | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?)|[aA][qQ][uU][aA]|[bB][lL][aA][cC][kK]|[bB][lL][uU][eE]|[fF][uU][cC][hH][sS][iI][aA]|[gG][rR][aA][yY]|[gG][rR][eE][eE][nN]|[lL][iI][mM][eE]|[mM][aA][rR][oO][oO][nN]|[nN][aA][vV][yY]|[oO][lL][iI][vV][eE]|[pP][uU][rR][pP][lL][eE]|[rR][eE][dD]|[sS][iI][lL][vV][eE][rR]|[tT][eE][aA][lL]|[wW][hH][iI][tT][eE]|[yY][eE][lL][lL][oO][wW])[\t\n\r ]*)$",
        },
    )
    mathvariant: TokenAttMathvariant | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    mathsize: str | TokenAttMathsize | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((-?[0-9]*([0-9]\.?|\.[0-9])[0-9]*(e[mx]|in|cm|mm|p[xtc]|%)?)|(negative)?((very){0,2}thi(n|ck)|medium)mathspace)[\t\n\r ]*)$",
        },
    )
    dir: TokenAttDir | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fontfamily: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fontweight: DeprecatedTokenAttFontweight | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fontstyle: DeprecatedTokenAttFontstyle | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fontsize: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((-?[0-9]*([0-9]\.?|\.[0-9])[0-9]*(e[mx]|in|cm|mm|p[xtc]|%)?)|(negative)?((very){0,2}thi(n|ck)|medium)mathspace)[\t\n\r ]*)$",
        },
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?)|[aA][qQ][uU][aA]|[bB][lL][aA][cC][kK]|[bB][lL][uU][eE]|[fF][uU][cC][hH][sS][iI][aA]|[gG][rR][aA][yY]|[gG][rR][eE][eE][nN]|[lL][iI][mM][eE]|[mM][aA][rR][oO][oO][nN]|[nN][aA][vV][yY]|[oO][lL][iI][vV][eE]|[pP][uU][rR][pP][lL][eE]|[rR][eE][dD]|[sS][iI][lL][vV][eE][rR]|[tT][eE][aA][lL]|[wW][hH][iI][tT][eE]|[yY][eE][lL][lL][oO][wW])[\t\n\r ]*)$",
        },
    )
    background: str | DeprecatedTokenAttBackground | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?)|[aA][qQ][uU][aA]|[bB][lL][aA][cC][kK]|[bB][lL][uU][eE]|[fF][uU][cC][hH][sS][iI][aA]|[gG][rR][aA][yY]|[gG][rR][eE][eE][nN]|[lL][iI][mM][eE]|[mM][aA][rR][oO][oO][nN]|[nN][aA][vV][yY]|[oO][lL][iI][vV][eE]|[pP][uU][rR][pP][lL][eE]|[rR][eE][dD]|[sS][iI][lL][vV][eE][rR]|[tT][eE][aA][lL]|[wW][hH][iI][tT][eE]|[yY][eE][lL][lL][oO][wW])[\t\n\r ]*)$",
        },
    )
    width: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((-?[0-9]*([0-9]\.?|\.[0-9])[0-9]*(e[mx]|in|cm|mm|p[xtc]|%)?)|(negative)?((very){0,2}thi(n|ck)|medium)mathspace)[\t\n\r ]*)$",
        },
    )
    height: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((-?[0-9]*([0-9]\.?|\.[0-9])[0-9]*(e[mx]|in|cm|mm|p[xtc]|%)?)|(negative)?((very){0,2}thi(n|ck)|medium)mathspace)[\t\n\r ]*)$",
        },
    )
    depth: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((-?[0-9]*([0-9]\.?|\.[0-9])[0-9]*(e[mx]|in|cm|mm|p[xtc]|%)?)|(negative)?((very){0,2}thi(n|ck)|medium)mathspace)[\t\n\r ]*)$",
        },
    )
    linebreak: MspaceAttributesLinebreak | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    indentalign: MspaceAttributesIndentalign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    indentshift: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((-?[0-9]*([0-9]\.?|\.[0-9])[0-9]*(e[mx]|in|cm|mm|p[xtc]|%)?)|(negative)?((very){0,2}thi(n|ck)|medium)mathspace)[\t\n\r ]*)$",
        },
    )
    indenttarget: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    indentalignfirst: MspaceAttributesIndentalignfirst | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    indentshiftfirst: str | MspaceAttributesIndentshiftfirst | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((-?[0-9]*([0-9]\.?|\.[0-9])[0-9]*(e[mx]|in|cm|mm|p[xtc]|%)?)|(negative)?((very){0,2}thi(n|ck)|medium)mathspace)[\t\n\r ]*)$",
        },
    )
    indentalignlast: MspaceAttributesIndentalignlast | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    indentshiftlast: str | MspaceAttributesIndentshiftlast | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((-?[0-9]*([0-9]\.?|\.[0-9])[0-9]*(e[mx]|in|cm|mm|p[xtc]|%)?)|(negative)?((very){0,2}thi(n|ck)|medium)mathspace)[\t\n\r ]*)$",
        },
    )
