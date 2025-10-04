from src.constants import *
from src.pn import pnJunction
import matplotlib.pyplot as plt

# esempio 1
def example1():
    p_si = pSilicon(N_A=1e16)
    n_si = nSilicon(N_D= 1e16)
    semiconductor = SiliconConstants()

    print("Fermi level (p-Si):", p_si.E_F)
    print("Fermi level (n-Si):", n_si.E_F)
    print("E_V:", p_si.E_V)
    print("E_i0:", p_si.E_i0)
    print("deltaE_p:", p_si.deltaE_p)
    print("D_p:", p_si.D_p)
    print("D_n:", n_si.D_n)
    print("n_i_intr:", semiconductor.n_i)


# esempio 2

def example2():
    pn = pnJunction(N_A = 5e16, N_D = 1e16)
    phi_vals = pn.phi(pn.x)
    energy_vals = pn.energy(pn.x)

    print("V_bi:", pn.V_bi, "V")
    print("x_p:", pn.x_p, "cm")
    print("x_n:", pn.x_n, "cm")


    # draw the plot
    plt.figure() # in order to draw more plots in a window
    plt.subplot(1,2,1) # how you put the plots in the window: (1,2,1) means 1 row, 2 columns, first graph
    plt.plot(pn.x, phi_vals, color='black', linewidth=2.0)
    plt.xlabel('x (cm)')
    plt.ylabel('Potential (V)')
    plt.title('Potential in a pn-junction')
    plt.grid(False)
    plt.xlim(pn.x_p - 0.5 * pn.w, pn.x_n + 0.5 * pn.w)
    plt.ylim(min(phi_vals) - 0.1, max(phi_vals) + 0.1)

    plt.subplot(1,2,2) 
    plt.plot(pn.x, energy_vals, color='black', linewidth=2.0)
    plt.xlabel('x (cm)')
    plt.ylabel('Energy (eV)')
    plt.title('Energy in a pn-junction')
    plt.grid(False)

    plt.tight_layout()
    plt.show()


example1()
example2()