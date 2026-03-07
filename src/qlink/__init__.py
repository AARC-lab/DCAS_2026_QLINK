from qlink._core import hello_from_bin
from .circuit import quantum_res_circuit,create_random_state, circuit_depth
from .metrics import ComputeExpress, cost_function, compute_avg_loss_gradient_stopiter, create_file
from .plot import plot_loss_comparison, plot_loss_landscape, plot_iter_vs_qubits_scatter
from .plot import replot_loss_comparison, replot_avgiter, replot_landscape

def hello() -> str:
    return hello_from_bin()
