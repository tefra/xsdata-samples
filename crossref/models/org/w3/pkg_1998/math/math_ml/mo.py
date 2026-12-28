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
from crossref.models.org.w3.pkg_1998.math.math_ml.malignmark import Malignmark
from crossref.models.org.w3.pkg_1998.math.math_ml.mglyph import Mglyph
from crossref.models.org.w3.pkg_1998.math.math_ml.mo_attributes_accent import (
    MoAttributesAccent,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mo_attributes_fence import (
    MoAttributesFence,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mo_attributes_form import (
    MoAttributesForm,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mo_attributes_indentalign import (
    MoAttributesIndentalign,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mo_attributes_indentalignfirst import (
    MoAttributesIndentalignfirst,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mo_attributes_indentalignlast import (
    MoAttributesIndentalignlast,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mo_attributes_indentshiftfirst import (
    MoAttributesIndentshiftfirst,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mo_attributes_indentshiftlast import (
    MoAttributesIndentshiftlast,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mo_attributes_largeop import (
    MoAttributesLargeop,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mo_attributes_linebreak import (
    MoAttributesLinebreak,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mo_attributes_linebreakstyle import (
    MoAttributesLinebreakstyle,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mo_attributes_maxsize import (
    MoAttributesMaxsize,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mo_attributes_movablelimits import (
    MoAttributesMovablelimits,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mo_attributes_separator import (
    MoAttributesSeparator,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mo_attributes_stretchy import (
    MoAttributesStretchy,
)
from crossref.models.org.w3.pkg_1998.math.math_ml.mo_attributes_symmetric import (
    MoAttributesSymmetric,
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
class Mo:
    class Meta:
        name = "mo"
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
    form: MoAttributesForm | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fence: MoAttributesFence | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    separator: MoAttributesSeparator | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lspace: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((-?[0-9]*([0-9]\.?|\.[0-9])[0-9]*(e[mx]|in|cm|mm|p[xtc]|%)?)|(negative)?((very){0,2}thi(n|ck)|medium)mathspace)[\t\n\r ]*)$",
        },
    )
    rspace: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((-?[0-9]*([0-9]\.?|\.[0-9])[0-9]*(e[mx]|in|cm|mm|p[xtc]|%)?)|(negative)?((very){0,2}thi(n|ck)|medium)mathspace)[\t\n\r ]*)$",
        },
    )
    stretchy: MoAttributesStretchy | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    symmetric: MoAttributesSymmetric | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    maxsize: str | MoAttributesMaxsize | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((-?[0-9]*([0-9]\.?|\.[0-9])[0-9]*(e[mx]|in|cm|mm|p[xtc]|%)?)|(negative)?((very){0,2}thi(n|ck)|medium)mathspace)[\t\n\r ]*)$",
        },
    )
    minsize: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((-?[0-9]*([0-9]\.?|\.[0-9])[0-9]*(e[mx]|in|cm|mm|p[xtc]|%)?)|(negative)?((very){0,2}thi(n|ck)|medium)mathspace)[\t\n\r ]*)$",
        },
    )
    largeop: MoAttributesLargeop | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    movablelimits: MoAttributesMovablelimits | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    accent: MoAttributesAccent | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    linebreak: MoAttributesLinebreak | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lineleading: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((-?[0-9]*([0-9]\.?|\.[0-9])[0-9]*(e[mx]|in|cm|mm|p[xtc]|%)?)|(negative)?((very){0,2}thi(n|ck)|medium)mathspace)[\t\n\r ]*)$",
        },
    )
    linebreakstyle: MoAttributesLinebreakstyle | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    linebreakmultchar: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    indentalign: MoAttributesIndentalign | None = field(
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
    indentalignfirst: MoAttributesIndentalignfirst | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    indentshiftfirst: str | MoAttributesIndentshiftfirst | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((-?[0-9]*([0-9]\.?|\.[0-9])[0-9]*(e[mx]|in|cm|mm|p[xtc]|%)?)|(negative)?((very){0,2}thi(n|ck)|medium)mathspace)[\t\n\r ]*)$",
        },
    )
    indentalignlast: MoAttributesIndentalignlast | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    indentshiftlast: str | MoAttributesIndentshiftlast | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[\t\n\r ]*((-?[0-9]*([0-9]\.?|\.[0-9])[0-9]*(e[mx]|in|cm|mm|p[xtc]|%)?)|(negative)?((very){0,2}thi(n|ck)|medium)mathspace)[\t\n\r ]*)$",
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
                    "name": "mglyph",
                    "type": Mglyph,
                },
                {
                    "name": "malignmark",
                    "type": Malignmark,
                },
            ),
        },
    )
