"""Signed three-point Bourdet derivative with logarithmic neighbour spacing."""
import numpy as np
import pandas as pd
from .superposition import equivalent_time


def bourdet_derivative(time_hr, pressure_psia, L=0.2, *, rates=None, durations=None, p0=None):
    """L in log10 decades; derivative dP/d ln(time coordinate), psi.

    Zero-time row is used as reference, never differentiated. Without it,
    supply p0 explicitly. Points without neighbours on both sides are NaN.
    """
    t, p = np.asarray(time_hr, float), np.asarray(pressure_psia, float)
    if t.ndim != 1 or t.shape != p.shape or len(t)<3 or not np.isfinite(t).all() or not np.isfinite(p).all() or (t<0).any() or (np.diff(t)<=0).any():
        raise ValueError('Require >=3 finite, strictly increasing nonnegative times and matching pressures.')
    if not np.isfinite(L) or L <= 0: raise ValueError('L must be positive decades.')
    if p0 is None:
        if t[0] != 0: raise ValueError('Supply pressure at shut-in (p0) if no zero-time row.')
        p0 = p[0]
    if not np.isfinite(p0): raise ValueError('p0 must be finite.')
    t, p = t[t>0], p[t>0]
    if (rates is None) != (durations is None): raise ValueError('Supply both rates and durations.')
    te = t if rates is None else equivalent_time(t, rates, durations)
    x = np.log(te); y = p-p0; d = np.full(len(t), np.nan); width=L*np.log(10)
    for i in range(1,len(t)-1):
        j=np.searchsorted(x,x[i]-width,side='right')-1
        k=np.searchsorted(x,x[i]+width,side='left')
        if j<0 or k>=len(t): continue
        a,b=x[i]-x[j],x[k]-x[i]
        d[i]=((y[i]-y[j])/a*b+(y[k]-y[i])/b*a)/(a+b)
    return pd.DataFrame(dict(time_hr=t, equivalent_time_hr=te, pressure_change_psi=y, derivative_psi=d))


def derivative_sensitivity(time_hr, pressure_psia, windows=(0.1,0.2,0.3), **kwargs):
    return {L: bourdet_derivative(time_hr,pressure_psia,L,**kwargs) for L in windows}
