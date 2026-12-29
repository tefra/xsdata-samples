from mathml.models.org.w3.pkg_1998.math.math_ml import Maligngroup
from mathml.models.org.w3.pkg_1998.math.math_ml import Malignmark
from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mfenced
from mathml.models.org.w3.pkg_1998.math.math_ml import Mn
from mathml.models.org.w3.pkg_1998.math.math_ml import Mrow
from mathml.models.org.w3.pkg_1998.math.math_ml import Mtable
from mathml.models.org.w3.pkg_1998.math.math_ml import Mtd
from mathml.models.org.w3.pkg_1998.math.math_ml import Mtr


obj = Math(
    choice=[
        Mrow(
            choice=[
                Mn(
                    content=[
                        '1',
                    ]
                ),
                Malignmark(

                ),
            ]
        ),
        Mfenced(
            choice=[
                Mn(
                    content=[
                        '1',
                    ]
                ),
                Malignmark(

                ),
            ]
        ),
        Mtable(
            mtr_or_mlabeledtr=[
                Mtr(
                    mtd=[
                        Mtd(
                            choice=[
                                Mn(
                                    content=[
                                        '1',
                                    ]
                                ),
                                Maligngroup(

                                ),
                                Malignmark(

                                ),
                            ]
                        ),
                    ]
                ),
            ]
        ),
    ]
)
