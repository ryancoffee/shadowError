#!/usr/bin/python3
import numpy as np
import matplotlib.pyplot as plt
import math

PLOTTING=True
DIM = 1<<7
XX,YY = np.meshgrid(np.arange(DIM),np.arange(DIM))
ZZ = np.zeros(XX.shape)
FX,FY = np.meshgrid(np.arange(-(DIM>>1),DIM>>1),np.arange(-(DIM>>1),DIM>>1))
RNG = np.random.default_rng(seed = 10)

def getX0Y0():
    return RNG.uniform(XX.shape[0]>>2,XX.shape[0]-(XX.shape[0]>>2)),RNG.uniform(XX.shape[1]>>2,XX.shape[1]-(XX.shape[1]>>2))

def filt2D(im):
    IM = np.fft.fft2(im)
    RR = np.sqrt(FX**2 + FY**2)
    F = np.zeros(RR.shape)
    inds = np.where(RR<FX.shape[0]/2.0)
    F[inds] = 0.5*(1+np.cos(2*math.pi*(RR[inds])/FX.shape[0]))
    FF = np.fft.fftshift(F)
    CROP = np.zeros(FF.shape,dtype=type(IM))
    CROP[:FF.shape[0]>>1,:FF.shape[1]>>1] = IM[:FF.shape[0]>>1,:FF.shape[1]>>1]
    CROP[:FF.shape[0]>>1,-1*(FF.shape[1]>>1):] = IM[:FF.shape[0]>>1,-1*(FF.shape[1]>>1):]
    CROP[-1*(FF.shape[0]>>1):,:FF.shape[1]>>1] = IM[-1*(FF.shape[0]>>1):,:FF.shape[1]>>1]
    CROP[-1*(FF.shape[0]>>1):,-1*(FF.shape[1]>>1):] = IM[-1*(FF.shape[0]>>1):,-1*(FF.shape[1]>>1):]
    return np.abs(np.fft.fft2(CROP*FF))

def edgefilt2D(im):
    IM = np.fft.fft2(im)
    RR = np.sqrt(FX**2 + FY**2)
    F = np.zeros(RR.shape)
    inds = np.where(RR<FX.shape[0]/2.0)
    F[inds] = 0.5*(1+np.cos(2*math.pi*RR[inds]/FX.shape[0])) 
    R0 = FX.shape[0]>>5
    maskinds = np.where(RR<R0)
    F[maskinds] *= 0.3
    FF = np.fft.fftshift(F)
    CROP = np.zeros(FF.shape,dtype=type(IM))
    CROP[:FF.shape[0]>>1,:FF.shape[1]>>1] = IM[:FF.shape[0]>>1,:FF.shape[1]>>1]
    CROP[:FF.shape[0]>>1,-1*(FF.shape[1]>>1):] = IM[:FF.shape[0]>>1,-1*(FF.shape[1]>>1):]
    CROP[-1*(FF.shape[0]>>1):,:FF.shape[1]>>1] = IM[-1*(FF.shape[0]>>1):,:FF.shape[1]>>1]
    CROP[-1*(FF.shape[0]>>1):,-1*(FF.shape[1]>>1):] = IM[-1*(FF.shape[0]>>1):,-1*(FF.shape[1]>>1):]
    out = np.abs(np.fft.fft2(CROP*FF)).astype(int)
    bs = int(np.log2(np.max(out)))-2
    out >>= bs
    return out

def runFullShadow(Rin=32):
    Rpow = int(np.log2(Rin))
    dx = []
    dy = []
    npix = []
    drsqr = []
    Rsqr = 1<<(Rpow*2) # R = 32, Rsqr = 32^2 = 1024
    R = 1<<Rpow
    for i in range(1<<2):
        x0,y0 = getX0Y0()
        inds = np.where( ((XX-x0)**2 + (YY-y0)**2) < Rsqr)
        npix += [len(inds[0])]
        ZZ = np.zeros(XX.shape)
        ZZ[inds] = 1<<4
        xc = np.sum(XX[inds]*ZZ[inds])/np.sum(ZZ[inds])
        yc = np.sum(YY[inds]*ZZ[inds])/np.sum(ZZ[inds])
        dx += [xc-x0]
        dy += [yc-y0]
        drsqr += [(xc-x0)**2 + (yc-y0)**2]

        if PLOTTING and i<5:
            plt.imshow(filt2D(ZZ).real)
            plt.colorbar()
            plt.show()

            plt.imshow(edgefilt2D(ZZ).real)
            plt.colorbar()
            plt.show()

    '''
    pct_rerr = 100*np.sqrt(np.mean(drsqr)/Rsqr)
    plt.plot(dx,dy,'.',label='err = %.4f %%'%(pct_rerr))
    plt.legend()
    plt.savefig('./figures/errors_naive_full_%i.png'%(1<<Rpow))
    plt.clf()


    print('full shadow error = %.4f %% with %i active pixels'%(pct_rerr,int(np.mean(npix))))

    h = [0]*(1<<10)
    for v in drsqr:
        h[min(len(h)-1,int(1000*np.sqrt(v)))] += 1

    plt.stairs(h,[.001*i for i in range((1<<10)+1)])
    plt.savefig('./figures/errorhist_naive_full_%i.png'%(1<<Rpow))
    plt.clf()
    return h
    '''
    return

'''
def runEdgeShadow(Rin=32):
    Rpow = int(np.log2(Rin))
    dx = []
    dy = []
    npix = [] 
    drsqr = []
    rng = np.random.default_rng(seed = 10)
    Rsqr = 1<<(Rpow*2) # R = 32, Rsqr = 32^2 = 1024
    for i in range(1<<12):
        x0,y0 = getX0Y0()
        inds = np.where( np.abs(((XX-x0)**2 + (YY-y0)**2) - Rsqr) < (Rsqr>>1))
        npix += [len(inds[0])]
        ZZ = np.zeros(XX.shape)
        ZZ[inds] = 1<<4
        xc = np.sum(XX[inds]*ZZ[inds])/np.sum(ZZ[inds])
        yc = np.sum(YY[inds]*ZZ[inds])/np.sum(ZZ[inds])
        dx += [xc-x0]
        dy += [yc-y0]
        drsqr += [(xc-x0)**2 + (yc-y0)**2]
        if PLOTTING and i<5:
            plt.imshow(ZZ)
            plt.show()

    pct_rerr = 100*np.sqrt(np.mean(drsqr)/Rsqr)
    plt.plot(dx,dy,'.',label='err = %.4f %%'%(pct_rerr))
    plt.legend()
    plt.savefig('./figures/errors_naive_edge_%i.png'%(1<<Rpow))
    plt.clf()

    print('edge shadow error = %.4f %% for %i active pixels'%(pct_rerr,int(np.mean(npix))))

    h = [0]*(1<<10)
    for v in drsqr:
        h[min(len(h)-1,int(1000*np.sqrt(v)))] += 1

    plt.stairs(h,[.001*i for i in range((1<<10)+1)])
    plt.savefig('./figures/errorhist_naive_edge_%i.png'%(1<<Rpow))
    plt.clf()

    return h
'''

def main():
    runFullShadow(DIM>>3)
    return

if __name__ == '__main__':
    main()
