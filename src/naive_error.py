#!/usr/bin/python3
import numpy as np
import matplotlib.pyplot as plt


def main():
    
    xtrue = []
    ytrue = []
    xpred = []
    ypred = []
    dx = []
    dy = []
    drsqr = []
    XX,YY = np.meshgrid(np.arange(1<<7),np.arange(1<<7))
    rng = np.random.default_rng(seed = 10)
    Rsqr = 1<<(5*2) # R = 32, Rsqr = 32^2 = 1024
    for i in range(1<<10):
        x0 = rng.normal(1<<6,1<<3)
        y0 = rng.normal(1<<6,1<<3)
        inds = np.where( ((XX-x0)**2 + (YY-y0)**2) < Rsqr)
        ZZ = np.zeros(XX.shape)
        ZZ[inds] = 1<<3
        xc = np.sum(XX[inds]*ZZ[inds])/np.sum(ZZ[inds])
        yc = np.sum(YY[inds]*ZZ[inds])/np.sum(ZZ[inds])
        dx += [xc-x0]
        dy += [yc-y0]
        drsqr += [(xc-x0)**2 + (yc-y0)**2]
        xtrue += [x0]
        ytrue += [y0]
        xpred += [xc]
        ypred += [yc]

    plt.plot(xtrue,ytrue,'.',label='true')
    plt.plot(xpred,ypred,'.',label='pred')
    plt.show()

    plt.plot(dx,dy,'.')
    plt.show()

    print(np.sqrt(np.mean(drsqr)))

    h = [0]*(1<<10)
    for v in drsqr:
        h[int(1000*np.sqrt(v))] += 1

    plt.stairs(h,[i for i in range((1<<10)+1)])
    plt.show()



    return

if __name__ == '__main__':
    main()
