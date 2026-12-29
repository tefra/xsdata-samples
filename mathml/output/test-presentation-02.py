from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mtable
from mathml.models.org.w3.pkg_1998.math.math_ml import Mtd
from mathml.models.org.w3.pkg_1998.math.math_ml import Mtr


obj = Math(
    choice=[
        Mtable(
            mtr_or_mlabeledtr=[
                Mtr(
                    mtd=[
                        Mtd(

                        ),
                    ]
                ),
            ],
            align='baseline -2'
        ),
    ]
)
