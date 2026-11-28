"""Rate history transforms for liquid pressure buildup, field units."""
import numpy as np


def _history(rates, durations):
    q, d = np.asarray(rates, float), np.asarray(durations, float)
    if q.ndim != 1 or d.ndim != 1 or len(q) != len(d) or not len(q):
        raise ValueError('Supply matching nonempty rate and duration vectors.')
    if not np.isfinite(q).all() or not np.isfinite(d).all() or (d <= 0).any() or (q < 0).any() or q[-1] <= 0:
        raise ValueError('Require finite nonnegative production rates, positive durations and final rate > 0.')
    return np.diff(np.r_[0., q]), np.cumsum(d[::-1])[::-1], q[-1]


def _time(t):
    t = np.asarray(t, float)
    if t.ndim != 1 or not np.isfinite(t).all() or (t <= 0).any():
        raise ValueError('Shut-in times must be finite positive hours.')
    return t


def generalized_horner(t, rates, durations):
    """Rate-weighted log10 superposition (STB/day); history oldest first, initially zero rate."""
    t = _time(t)
    dq, ages, _ = _history(rates, durations)
    return np.sum(dq[:, None] * np.log1p(ages[:, None]/t)/np.log(10), axis=0)


def equivalent_time(t, rates, durations):
    """Rate-history equivalent time (hours), asymptotic to elapsed time near shut-in."""
    t = _time(t)
    dq, ages, last = _history(rates, durations)
    x = t * np.exp(-np.sum((dq/last)[:, None]*np.log1p(t/ages[:, None]), axis=0))
    if not np.isfinite(x).all() or (x <= 0).any() or (np.diff(x) <= 0).any():
        raise ValueError('Equivalent time is not strictly increasing; review rate history or use elapsed-time diagnostic.')
    return x
