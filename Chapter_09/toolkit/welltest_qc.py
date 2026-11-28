"""Audit-first pressure data QC. Suspect flags are not automatic exclusions."""
from pathlib import Path
import numpy as np
import pandas as pd
from .bourdet import bourdet_derivative, derivative_sensitivity


def load_buildup_data(data, time_col='delta_time_hr', pressure_col='BHP_psia'):
    df=pd.read_csv(data) if isinstance(data,(str,Path)) else data.copy()
    df=df[[time_col,pressure_col]].rename(columns={time_col:'time_hr',pressure_col:'pressure_psia'})
    df['source_row']=np.arange(len(df))
    df[['time_hr','pressure_psia']]=df[['time_hr','pressure_psia']].apply(pd.to_numeric,errors='raise')
    if not np.isfinite(df[['time_hr','pressure_psia']]).all().all() or (df.time_hr<0).any() or df.time_hr.duplicated().any():
        raise ValueError('Invalid or duplicate times/pressures; resolve explicitly before analysis.')
    return df.sort_values('time_hr').reset_index(drop=True)


def flag_outliers(df, factor=4., min_jump_psi=10.):
    """Isolated reversal exceeding neighbour trend and absolute threshold. Review flags manually."""
    if factor<=0 or min_jump_psi<0: raise ValueError('Invalid QC thresholds.')
    df=df.copy(); p=df.pressure_psia.to_numpy(); t=df.time_hr.to_numpy()
    df['qc_flag']=False; df['qc_reason']=''
    for i in range(1,len(p)-1):
        left,right=p[i]-p[i-1],p[i+1]-p[i]
        ref=max(abs(p[i+1]-p[i-1]),min_jump_psi/factor)
        if left*right<0 and min(abs(left),abs(right))>factor*ref:
            df.loc[i,['qc_flag','qc_reason']]=[True,'Isolated pressure reversal; review']
    return df


def analyze_buildup(data, *, time_col='delta_time_hr', pressure_col='BHP_psia', approved_exclusions=(), tolerance=1e-7, L=0.2, windows=(0.1,0.2,0.3), rates=None, durations=None, p0=None, factor=4., min_jump_psi=10.):
    """Return raw audit table, accepted data, raw/QC derivatives and sensitivity.
    Exclusions must be explicitly approved by time (hours). No automatic deletion.
    """
    raw=flag_outliers(load_buildup_data(data,time_col,pressure_col),factor,min_jump_psi)
    raw['excluded']=False
    for t in approved_exclusions:
        match=np.isclose(raw.time_hr,t,atol=tolerance,rtol=0)
        if match.sum()!=1 or t==0 or (raw.loc[match,'time_hr']==0).any(): raise ValueError(f'Exclusion must match exactly one nonzero time: {t}')
        raw.loc[match,'excluded']=True
        raw.loc[match,'qc_reason']=raw.loc[match,'qc_reason'].replace('', 'Engineer-approved exclusion')
    qc=raw.loc[~raw.excluded].copy()
    opts=dict(rates=rates,durations=durations,p0=p0)
    def calc(d): return bourdet_derivative(d.time_hr,d.pressure_psia,L,**opts)
    return dict(raw_data=raw,qc_data=qc,raw_derivative=calc(raw),derivative=calc(qc),sensitivity=derivative_sensitivity(qc.time_hr,qc.pressure_psia,windows,**opts))


def plot_diagnostic(result, *, title='Buildup diagnostic', equivalent_axis=False):
    """Raw and QC signed derivatives retained; nonpositive values omitted only on log axes."""
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(8,5),layout='constrained')
    key='equivalent_time_hr' if equivalent_axis else 'time_hr'
    for name,label in [('raw_derivative','Raw derivative'),('derivative','QC derivative')]:
        d=result[name]; ax.loglog(d[key],d.derivative_psi.where(d.derivative_psi>0),'.-',label=label,alpha=.65)
    d=result['derivative']; ax.loglog(d[key],d.pressure_change_psi.where(d.pressure_change_psi>0),'.',label='QC pressure change')
    ax.set(xlabel=('Equivalent time' if equivalent_axis else 'Shut-in time')+' (hr)',ylabel='Pressure change / derivative (psi)',title=title)
    ax.grid(True,which='both',alpha=.2); ax.legend()
    ax.text(.02,.02,f"QC derivative <=0: {(d.derivative_psi<=0).sum()}; unavailable: {d.derivative_psi.isna().sum()}",transform=ax.transAxes,fontsize=8)
    return fig,ax
