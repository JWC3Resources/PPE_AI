"""Classical and generalized Horner regression on engineer-selected trial windows."""
import numpy as np
from scipy.stats import linregress
from .superposition import generalized_horner


def horner_Pstar(data, rates, durations, lo, hi, *, method='generalized', mu=None, B=None):
    """data: Nx2 elapsed hours / psia. Classical uses last rate and duration only.
    Returns slope, intercept, R², conditional kh and plot arrays. No automatic IARF validation.
    """
    a=np.asarray(data,float)
    if a.ndim!=2 or a.shape[1]!=2 or not np.isfinite(a).all() or (a[:,0]<0).any() or (np.diff(a[:,0])<=0).any(): raise ValueError('Expected finite Nx2 data with strictly increasing nonnegative times.')
    if not 0<lo<hi: raise ValueError('Require 0 < lo < hi.')
    t,p=a[a[:,0]>0].T
    weighted=generalized_horner(t,rates,durations)
    if method=='generalized': x=weighted; factor=1.
    elif method=='classical': x=np.log10(1+float(durations[-1])/t); factor=float(rates[-1])
    else: raise ValueError('Unknown method.')
    mask=(t>=lo)&(t<=hi)
    if mask.sum()<3: raise ValueError('Need at least three fit points.')
    fit=linregress(x[mask],p[mask]); m=-fit.slope/factor
    kh=None
    if (mu is None)!=(B is None): raise ValueError('Supply both mu and B.')
    if mu is not None:
        if not np.isfinite([mu,B]).all() or mu<=0 or B<=0: raise ValueError('Positive finite fluid properties required.')
        if m>0: kh=162.6*mu*B/m
    return dict(Pstar_psia=fit.intercept,slope=fit.slope,normalized_slope=m,R2=fit.rvalue**2,kh_mdft=kh,fit_mask=mask,x=x,pressure_psia=p,time_hr=t,n_fit=int(mask.sum()),method=method)
