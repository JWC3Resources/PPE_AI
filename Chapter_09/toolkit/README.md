# CarbonStrata PETRA Well-Test Toolkit v0.1.0

Reusable educational Python routines for liquid buildup pressure QC, Bourdet derivatives and Horner interpretation. Place the entire `toolkit/` folder at the root of PETRA-PPE-AI. Python 3.9+; dependencies: numpy, pandas, scipy, matplotlib. No commercial well-test package required.

## Six files
- `__init__.py`: public imports and version
- `welltest_qc.py`: CSV/DataFrame input, suspect flags, explicit exclusions, audit tables, diagnostic plots
- `bourdet.py`: signed derivative, sensitivity windows
- `horner.py`: classical and generalized regression, conditional flow capacity
- `superposition.py`: rate-weighted Horner and equivalent-time transformation
- `README.md`: instructions and verification examples

## Colab setup (after uploading folder to GitHub)

```python
!git clone https://github.com/mansoorz353/PETRA-PPE-AI.git
import sys
sys.path.insert(0, '/content/PETRA-PPE-AI')
from toolkit import analyze_buildup, plot_diagnostic, horner_Pstar
```
For reproducibility, pin a reviewed Git commit or release rather than always using the latest branch. Upload the two original CSVs to the Colab session separately, or use their actual repository paths.

## Example: E-3 SAND post-acid case

```python
rates = [3565., 4006., 4398.]  # STB/day, oldest first
hours = [24., 23.95, 5+28/60]  # documented periods, hours
# First pass: flags only, no points excluded
raw = analyze_buildup('post_acid_buildup.csv', rates=rates, durations=hours)
print(raw['raw_data'].query('qc_flag'))
# After reviewing the original table and neighbours, explicitly approve exclusions
r = analyze_buildup('post_acid_buildup.csv', rates=rates, durations=hours,
                    approved_exclusions=[0.0208333, 0.0958333], L=0.2)
print(r['raw_data'].query('excluded'))
fig, ax = plot_diagnostic(r, title='Post-acid | QC sensitivity')
fig.savefig('diagnostic.png', dpi=200)
r['raw_data'].to_csv('qc_audit.csv', index=False)
r['derivative'].to_csv('derivative.csv', index=False)
for L, table in r['sensitivity'].items():
    table.to_csv(f'derivative_L{L}.csv', index=False)
for method in ['classical', 'generalized']:
    fit = horner_Pstar(r['qc_data'][['time_hr','pressure_psia']], rates, hours,
                      0.2, 1.16, method=method, mu=0.70, B=1.37)
    print(method, fit['Pstar_psia'], fit['kh_mdft'], fit['R2'])
```
Use `time_col` and `pressure_col` for different column names. Input units must already be hours and psia. If the zero-time pressure is absent supply `p0` explicitly. For elapsed-time derivatives omit rates/durations. No raw CSV is overwritten. Source rows are zero-based data-row indices. Invalid/missing/duplicate times are rejected, not silently repaired. The local reversal heuristic is conservative and does not detect every anomaly; manual review is mandatory. In the supplied post-acid CSV the default heuristic flags the 0.0958333 h point, but not the 0.0208333 h point; both can be explicitly excluded after review. These are suspect readings, not proven measurement errors.

## Mathematics and limitations

Bourdet: weighted left/right slopes with respect to natural log of elapsed or equivalent time. L is a minimum neighbour separation in **base-10 decades**; L=0.2 corresponds to 0.2 ln(10) in natural-log coordinates. Larger L sacrifices resolution. Points without a full two-sided window return NaN; irregular spacing can increase the effective window. Signed values are preserved, including negatives; only positive values appear on log axes. Compare L=0.1, 0.2, 0.3 rather than optimizing for a visually flat curve. No automatic regime classification or smoothing selection is claimed.

Generalized Horner: X = sum(delta_q * log10(1 + age / shut-in time)); p = Pstar - m' X. Rate history starts from zero in this model; include all relevant rate changes, oldest first. Equivalent time uses the same rate history and is normalized to elapsed time in the early-time limit. These are radial-flow superposition transforms, not universal corrections for all flow regimes. Classical mode assumes only the last rate and duration; its limitations must be assessed. Flow capacity is conditional on radial-flow validity and correct fluid properties. A high R² is not proof of radial flow. Pstar is not automatically average reservoir pressure. No depletion attribution, automatic skin estimation, or unverified drainage radius is included.

## Verification performed

Analytical logarithmic pressure response: derivative = 7 psi at every supported point (numerical tolerance). Single-rate generalized Horner reduces to rate times classical Horner; equivalent time reduces to Agarwal equivalent time. Both supplied CSVs executed successfully: 131 pre-acid, 143 post-acid; 141 post-acid retained after two explicit exclusions. Using identical QC data and trial windows, pre-acid Pstar = 5580.163 psia for both methods; post-acid classical = 5417.624 psia (last documented period), generalized = 5432.278 psia. Conditional kh differs from reported values; trial windows and prior production history require independent validation. Not field-certified or a substitute for specialist analysis.

## Quick analytical regression check
```python
import numpy as np
from toolkit import generalized_horner, equivalent_time, bourdet_derivative, horner_Pstar

t = np.geomspace(.001, 100, 301)
assert np.allclose(generalized_horner(t,[1200],[3]),1200*np.log10(1+3/t))
assert np.allclose(equivalent_time(t,[1200],[3]),3*t/(3+t))
d = bourdet_derivative(t,5000+7*np.log(t/.001),p0=5000)
assert np.allclose(d.derivative_psi.dropna(),7)
x = generalized_horner(t,[1200],[3])
f = horner_Pstar(np.column_stack([t,5500-.004*x]),[1200],[3],.01,10)
assert np.isclose(f['Pstar_psia'],5500) and np.isclose(f['normalized_slope'],.004)
```
