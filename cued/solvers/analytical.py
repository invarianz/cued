import numpy as np

from cued.main import inital_condition
from cued.utility.njit import conditional_njit

class deltaPulseSolver():
    """
    This class solves the EOM for a single Delta pulse
    it relies on a starting density matrix in vector form
    and outputs the result after the Delta pulse application.
    This is a velocity gauge calculation i.e. the resulting density
    matrix is shifted by A_0/2
    """
    def __init__(
        self,
        A0: np.double,
        y0
    ):

        y0 = initial_condition(energies,
                               e_fermi,
                               temperature,
                               dtype
            )
