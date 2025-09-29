import constants as cst
import numpy as np
from math import log, exp 


class pnJunction(cst.nSilicon, cst.pSilicon):
    def __init__(self, x):
        self.V_bi = (self.constants.kBT / self.constants.Q) * log((self.N_D * self.N_A)/(self.n_i**2))
        self.x_p = ((2 * self.epsilon_s * self.V_bi)/(self.constants.Q * self.N_A * (1 + self.N_A / self.N_D)))**0.5
        self.x_n = ((2 * self.epsilon_s * self.V_bi)/(self.constants.Q * self.N_D * (1 + self.N_D / self.N_A)))**0.5
        self.E_Cj = -self.constants.Q * self.phi
        x = np.linspace(-self.x_p - 100, self.x_n + 100, 1000)
        
        if x < self.x_p:
            self.E_Cp = self.E_C
            self.E_Vp = self.E_V
            self.E_Fp = self.E_F       
        
        if x > self.x_n:
            self.E_Cn = self.E_C - (self.constants.Q * self.V_bi)
            self.E_Vn = self.E_V - (self.constants.Q * self.V_bi)
            self.E_Fn = self.E_F - (self.constants.Q * self.V_bi)


    def phi(self, x):
        self.phi = np.where(
            x < 0,
            -self.V_bi + ((self.constants.Q * self.N_A)/(2* self.epsilon_s))*(self.x_p + x)**2,   # p side depletion region
            -((self.constants.Q * self.N_D)/(2* self.epsilon_s))*(x - self.x_n)**2,               # n side depletion region
        )
        return self.phi


