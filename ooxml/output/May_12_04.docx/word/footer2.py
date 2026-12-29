from ooxml.models.ct_acc import CtR2
from ooxml.models.ct_fld_char import CtFldChar
from ooxml.models.ct_frame_pr import CtFramePr
from ooxml.models.ct_p import CtP
from ooxml.models.ct_para_rpr import CtParaRpr
from ooxml.models.ct_ppr import CtPpr
from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.ftr import Ftr
from ooxml.models.space_value import SpaceValue
from ooxml.models.st_fld_char_type import StFldCharType
from ooxml.models.st_hanchor import StHanchor
from ooxml.models.st_vanchor import StVanchor
from ooxml.models.st_wrap import StWrap
from ooxml.models.st_xalign import StXalign


obj = Ftr(
    choice=[
        CtP(
            p_pr=CtPpr(
                p_style=CtString2(
                    val='Footer'
                ),
                frame_pr=CtFramePr(
                    wrap=StWrap.AROUND,
                    h_anchor=StHanchor.MARGIN,
                    v_anchor=StVanchor.TEXT,
                    x_align=StXalign.CENTER,
                    y=1
                ),
                r_pr=CtParaRpr(
                    choice=[
                        CtString2(
                            val='PageNumber'
                        ),
                    ]
                )
            ),
            choice=[
                CtR2(
                    r_pr=CtRpr2(
                        choice=[
                            CtString2(
                                val='PageNumber'
                            ),
                        ]
                    ),
                    choice=[
                        CtFldChar(
                            fld_char_type=StFldCharType.BEGIN
                        ),
                    ]
                ),
                CtR2(
                    r_pr=CtRpr2(
                        choice=[
                            CtString2(
                                val='PageNumber'
                            ),
                        ]
                    ),
                    choice=[
                        CtR2.InstrText(
                            value='PAGE  ',
                            space=SpaceValue.PRESERVE
                        ),
                    ]
                ),
                CtR2(
                    r_pr=CtRpr2(
                        choice=[
                            CtString2(
                                val='PageNumber'
                            ),
                        ]
                    ),
                    choice=[
                        CtFldChar(
                            fld_char_type=StFldCharType.SEPARATE
                        ),
                    ]
                ),
                CtR2(
                    r_pr=CtRpr2(
                        choice=[
                            CtString2(
                                val='PageNumber'
                            ),
                            CtRpr2.NoProof(

                            ),
                        ]
                    ),
                    choice=[
                        CtR2.T(
                            value='2'
                        ),
                    ]
                ),
                CtR2(
                    r_pr=CtRpr2(
                        choice=[
                            CtString2(
                                val='PageNumber'
                            ),
                        ]
                    ),
                    choice=[
                        CtFldChar(
                            fld_char_type=StFldCharType.END
                        ),
                    ]
                ),
            ],
            rsid_r=b'\x00\x00\x00\x00',
            rsid_rdefault=b'\x00c8\xba'
        ),
        CtP(
            p_pr=CtPpr(
                p_style=CtString2(
                    val='Footer'
                )
            ),
            rsid_r=b'\x00\x00\x00\x00',
            rsid_rdefault=b'\x00c8\xba'
        ),
    ]
)
