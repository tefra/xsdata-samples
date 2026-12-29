from ooxml.models.ct_acc import CtR2
from ooxml.models.ct_border_1 import CtBorder1
from ooxml.models.ct_fonts_1 import CtFonts1
from ooxml.models.ct_height import CtHeight
from ooxml.models.ct_jc import CtJc
from ooxml.models.ct_jc_table import CtJcTable
from ooxml.models.ct_p import CtP
from ooxml.models.ct_para_rpr import CtParaRpr
from ooxml.models.ct_ppr import CtPpr
from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_sdt_content_block import CtRow1
from ooxml.models.ct_sdt_content_block import CtTbl
from ooxml.models.ct_sdt_content_block import CtTc
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.ct_tbl_cell_mar import CtTblCellMar
from ooxml.models.ct_tbl_grid import CtTblGrid
from ooxml.models.ct_tbl_grid_col import CtTblGridCol
from ooxml.models.ct_tbl_layout_type import CtTblLayoutType
from ooxml.models.ct_tbl_look import CtTblLook
from ooxml.models.ct_tbl_pr import CtTblPr
from ooxml.models.ct_tbl_width import CtTblWidth
from ooxml.models.ct_tc_borders import CtTcBorders
from ooxml.models.ct_tc_pr import CtTcPr
from ooxml.models.ct_tr_pr import CtTrPr
from ooxml.models.ct_tr_pr_base import CtTrPrBase
from ooxml.models.ct_vertical_jc import CtVerticalJc
from ooxml.models.hdr import Hdr
from ooxml.models.space_value import SpaceValue
from ooxml.models.st_border import StBorder
from ooxml.models.st_jc_2 import StJc2
from ooxml.models.st_jc_table import StJcTable
from ooxml.models.st_tbl_layout_type import StTblLayoutType
from ooxml.models.st_tbl_width import StTblWidth
from ooxml.models.st_vertical_jc import StVerticalJc


obj = Hdr(
    choice=[
        CtTbl(
            choice=[
                CtTblPr(
                    tbl_w=CtTblWidth(
                        w=8677,
                        type_value=StTblWidth.DXA
                    ),
                    jc=CtJcTable(
                        val=StJcTable.CENTER
                    ),
                    tbl_cell_spacing=CtTblWidth(
                        w=0,
                        type_value=StTblWidth.DXA
                    ),
                    tbl_ind=CtTblWidth(
                        w=-321,
                        type_value=StTblWidth.DXA
                    ),
                    tbl_layout=CtTblLayoutType(
                        type_value=StTblLayoutType.FIXED
                    ),
                    tbl_cell_mar=CtTblCellMar(
                        left=CtTblWidth(
                            w=0,
                            type_value=StTblWidth.DXA
                        ),
                        right=CtTblWidth(
                            w=0,
                            type_value=StTblWidth.DXA
                        )
                    ),
                    tbl_look=CtTblLook(
                        val=b'\x00\x00'
                    )
                ),
                CtTblGrid(
                    grid_col=[
                        CtTblGridCol(
                            w=8677
                        ),
                    ]
                ),
                CtRow1(
                    tr_pr=CtTrPr(
                        choice=[
                            CtHeight(
                                val=308
                            ),
                            CtTrPrBase.TblCellSpacing(
                                w=0,
                                type_value=StTblWidth.DXA
                            ),
                            CtJcTable(
                                val=StJcTable.CENTER
                            ),
                        ]
                    ),
                    choice=[
                        CtTc(
                            tc_pr=CtTcPr(
                                tc_w=CtTblWidth(
                                    w=8677,
                                    type_value=StTblWidth.DXA
                                ),
                                tc_borders=CtTcBorders(
                                    top=CtBorder1(
                                        val=StBorder.NIL
                                    ),
                                    left=CtBorder1(
                                        val=StBorder.NIL
                                    ),
                                    bottom=CtBorder1(
                                        val=StBorder.SINGLE,
                                        sz=12
                                    ),
                                    right=CtBorder1(
                                        val=StBorder.NIL
                                    )
                                ),
                                v_align=CtVerticalJc(
                                    val=StVerticalJc.CENTER
                                )
                            ),
                            choice=[
                                CtP(
                                    p_pr=CtPpr(
                                        p_style=CtString2(
                                            val='Subtitle'
                                        ),
                                        jc=CtJc(
                                            val=StJc2.CENTER
                                        ),
                                        r_pr=CtParaRpr(
                                            choice=[
                                                CtFonts1(
                                                    ascii='Verdana',
                                                    h_ansi='Verdana'
                                                ),
                                                CtParaRpr.B(

                                                ),
                                                CtParaRpr.BCs(

                                                ),
                                                CtParaRpr.Sz(
                                                    val=18
                                                ),
                                            ]
                                        )
                                    ),
                                    choice=[
                                        CtR2(
                                            r_pr=CtRpr2(
                                                choice=[
                                                    CtFonts1(
                                                        ascii='Verdana',
                                                        h_ansi='Verdana'
                                                    ),
                                                    CtRpr2.B(

                                                    ),
                                                    CtRpr2.BCs(

                                                    ),
                                                    CtRpr2.Sz(
                                                        val=18
                                                    ),
                                                ]
                                            ),
                                            choice=[
                                                CtR2.T(
                                                    value='IASWR Listserv Announcements                                                              May 12, 2004                                                   ',
                                                    space=SpaceValue.PRESERVE
                                                ),
                                            ]
                                        ),
                                        CtR2(
                                            r_pr=CtRpr2(
                                                choice=[
                                                    CtFonts1(
                                                        ascii='Verdana',
                                                        h_ansi='Verdana'
                                                    ),
                                                    CtRpr2.B(

                                                    ),
                                                    CtRpr2.BCs(

                                                    ),
                                                    CtRpr2.Sz(
                                                        val=18
                                                    ),
                                                ]
                                            ),
                                            choice=[
                                                CtR2.T(
                                                    value='   ',
                                                    space=SpaceValue.PRESERVE
                                                ),
                                            ]
                                        ),
                                    ],
                                    rsid_r=b'\x00\x00\x00\x00',
                                    rsid_rdefault=b'\x00c8\xba'
                                ),
                            ]
                        ),
                    ],
                    rsid_r=b'\x00\x00\x00\x00'
                ),
            ]
        ),
        CtP(
            p_pr=CtPpr(
                p_style=CtString2(
                    val='Header'
                )
            ),
            rsid_r=b'\x00\x00\x00\x00',
            rsid_rdefault=b'\x00c8\xba'
        ),
    ]
)
