import numpy as np
import matplotlib.pyplot as plt

def main():
    x = np.linspace(-20, 40, 1000)

    g = gaussian_function(x, x0=10, sigma=2)
    G = primitive(x, g)

    plt.plot(x,g, label='Gaussian function')
    plt.fill_between(x,g,0,alpha=0.5)
    plt.plot(x,G, label='Error function')
    plt.ylim(0,1)
    plt.xlim(0,20)
    plt.legend()
    plt.show()

def gaussian_function(x, x0, sigma):
    norm = (1 / (sigma * np.sqrt(2*np.pi)))
    y = norm * np.exp(-(x-x0)**2 / (2*sigma**2))
    return y

def primitive(x, y):
    dx = x[1] - x[0]
    Y = np.cumsum(y) * dx
    return Y

main()
