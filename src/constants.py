from math import log, exp              

class GeneralConstants:
    def __init__(self, T):
        self.Q = 1.6021766340 * 10 ** -19 # Coulomb
        self.kB = 8.617333262 * 10 ** -5 # eV K^-1
        self.T = T


    @property
    def kBT(self):
        return self.kB * self.T
    


class SiliconConstants:
    def __init__(self):
        self.constants = GeneralConstants()
        self.epsilon_s = 1.0351918979 * 10 ** -12  # F / cm  # DOC
        self.E_gap = 1.12 # eV # DOC
        self.E_C = -4.05 # eV  # DOC
        self.mu_n = 1350 # cm²/V·s # DOC
        self.mu_p = 480 # cm²/V·s # DOC
    

    @property
    def N_C(self):
        '''value in cm^-3'''
        self.N_C = 2.8 * 10 ** 19 

        # TODO: define N_C function 


    @property
    def N_V(self):
        '''value in cm^-3'''
        self.N_V = 1.04 * 10 ** 19 

        # TODO: define N_V function 


    @property
    def D_n(self):
        '''value in cm^2/s'''
        self.D_n = self.mu_n * self.constants.kBT / self.constants.Q


    @property
    def D_p(self):
        '''value in cm^2/s'''
        self.D_p = self.mu_p * self.constants.kBT / self.constants.Q


    @property
    def E_V(self):
        '''value in eV'''
        self.E_V = self.E_C - self.E_gap


    @property
    def E_i0(self):
        '''value in eV'''
        self.E_i0 = (self.E_V + self.E_C) / 2

    
    @property
    def n_i(self):
        '''value in cm^-3'''
        self.n_i = (self.N_C * self.N_V) ** 0.5 * exp(-self.E_gap / (2 * self.constants.kBT)) 

#################################################

# full ionization: n = N_D and p = N_A
class pSilicon(SiliconConstants):
    def __init__(self, N_A):
        self.N_A = N_A
    
    @property
    def Fermi(self):
        self.deltaE_p = self.constants.kBT * log(self.N_V/self.N_A)
        self.E_F = self.deltaE_p + self.E_V



class nSilicon(SiliconConstants):
    def __init__(self, N_D):
        self.N_D = N_D


    @property
    def Fermi(self):
        self.deltaE_n = self.constants.kBT * log(self.N_D/self.N_C)
        self.E_F = self.deltaE_n + self.E_C