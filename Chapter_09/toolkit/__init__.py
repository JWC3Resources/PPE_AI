"""CarbonStrata / PETRA well-test educational toolkit."""
from .welltest_qc import load_buildup_data, flag_outliers, analyze_buildup, plot_diagnostic
from .bourdet import bourdet_derivative, derivative_sensitivity
from .horner import horner_Pstar
from .superposition import generalized_horner, equivalent_time
__version__ = '0.1.0'
