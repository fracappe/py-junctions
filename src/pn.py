import src.constants as cst
import numpy as np
from math import log, exp 
import matplotlib.pyplot as plt



class pnJunction:
    def __init__(self, N_A, N_D):
        self.constants = cst.GeneralConstants(T = 300)
        self.p = cst.pSilicon(N_A)
        self.n = cst.nSilicon(N_D)
        self.V_bi = (self.constants.kBT / self.constants.Q) * log((self.n.N_D * self.p.N_A)/(self.p.n_i**2))
        self.x_p = -((2 * self.p.epsilon_s * self.V_bi)/(self.constants.Q * self.p.N_A * (1 + self.p.N_A / self.n.N_D)))**0.5
        self.x_n = ((2 * self.p.epsilon_s * self.V_bi)/(self.constants.Q * self.n.N_D * (1 + self.n.N_D / self.p.N_A)))**0.5    
        self.w = self.x_n - self.x_p         # depletion region width
        self.x = np.linspace(self.x_p - 0.5 * self.w, self.x_n + 0.5 * self.w, 1000)

    
    def phi(self, x):
        x = np.asarray(x, dtype = float)
        out = np.empty_like(x, dtype = float)

        mask_left = x < self.x_p                  # the neutral p side
        mask_p = (x >= self.x_p) & (x < 0)        # the depletion region, p side
        mask_n = (x >= 0) & (x < self.x_n)        # the depletion region, n side
        mask_right = x >= self.x_n                # the neutral n side

        phi_xp = -self.V_bi
        phi_xn = 0


        out[mask_left] = phi_xp                  # potential in the neutral p side
        out[mask_p] =- self.V_bi + ((self.constants.Q * self.p.N_A) / (2 * self.p.epsilon_s)) * ( self.x_p - x[mask_p])**2     # potential in the p depletion region. here I used x_p-x instead og x_p+x because x_p is negative
        out[mask_n] = ((-self.constants.Q * self.n.N_D) / (2 * self.p.epsilon_s)) * (x[mask_n] - self.x_n)**2                   # potential in the n depletion region
        out[mask_right] = phi_xn                 # potential in the neutral n side

        # IF YOU WANT TO USE REVERSED REFERENCE FRAME:
        # phi_xp = 0
        # phi_xn = self.V_bi


        # out[mask_left] = phi_xp                  # potential in the neutral p side
        # out[mask_p] =((self.constants.Q * self.p.N_A) / (2 * self.p.epsilon_s)) * ( self.x_p - x[mask_p])**2     # potential in the p depletion region
        # out[mask_n] = self.V_bi + ((-self.constants.Q * self.n.N_D) / (2 * self.p.epsilon_s)) * (x[mask_n] - self.x_n)**2   # potential in the n depletion region
        # out[mask_right] = phi_xn                 # potential in the neutral n side

        return out
    
    def energy(self, x):
        return -self.constants.Q * self.phi(x)  
    

# ora cimentiamoci IN una cosa più grande di me 

# THIS BLOCK IS EXECUTED ONLY IF YOU RUN DIRECTLY THIS FILE
if __name__ == "__main__":
    # default parametrs
    N_A = 1e16
    N_D = 1e16

    pn = pnJunction(N_A, N_D)
    phi_vals = pn.phi(pn.x)

    plt.plot(pn.x, phi_vals, color='black', linewidth=2.0)
    plt.plot(pn.x, pn.E_dep, color='black', linewidth=2.0)
    plt.xlim(min(pn.x), max(pn.x))
    plt.ylim(min(phi_vals), max(phi_vals))
    plt.tight_layout()
    plt.show()


