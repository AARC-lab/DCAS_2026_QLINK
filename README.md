# Q-LINK: Quantum Layerwise Information Residual Network via Messenger Qubit

This repository provides the reference implementation of **Q-LINK (Quantum Layerwise Information Residual Network via Messenger Qubit)**, a residual-like quantum circuit architecture designed to mitigate barren plateau effects in variational quantum algorithms by introducing a single messenger qubit.

Q-LINK enables layerwise residual information flow without circuit splitting or intermediate measurements, and improves both trainability and convergence efficiency.

The repository includes:
- **Q-LINK (Fixed)**: residual coupling gates are fixed.
- **Q-LINK (Adaptive)**: residual coupling gates are trainable.
- **Vanilla**: variational quantum circuit as a baseline (no messenger residual module).

The flowchart is as follows:

![image](qlink_flowchat/QLINK.png)
*Detailed architecture of the Q-LINK model. The circuit consists of a main variational circuit path acting on data qubits and a messenger qubit path that enables residual-like information exchange across layers. The interaction between the main path and the messenger path is illustrated schematically. Q-LINK includes a fixed with Rxx gate parameters set to pi/4, denoted as Q-LINK (Fixed) and an adaptive model with trainable Rxx gate parameters denoted as Q-LINK (Adaptive)*

## Code Architecture
```bash
.
├── qlink
│   ├── circuit 
│   │   ├── __init__.py
│   │   ├── quantum_circuit_depth.py # compute the circuit's depth
│   │   ├── quantum_circuit.py # construct the random quantum circuit
│   │   └── quantum_state.py # construct the random input state
│   ├── metrics
│   │   ├── __init__.py
│   │   ├── compute_expressibility.py # compute circuit's expressibility
│   │   ├── computer_avg_loss_gradient.py # compute average loss and gradient
│   │   ├── cost_function.py
│   │   └── create_file.py # create all the necessary files
│   ├── plot
│   │   ├── __init__.py
│   │   ├── plot.py # plot the graph
│   │   └── replot.py # after we get all the data, we can replot them
│   ├── __init__.py
│   └── py.typed
└── lib.rs
```
## Simulation Setup
All experiments are performed using stochastic gradient descent (SGD) with a learning rate of 0.1.  
- Number of qubits: 5–10 (including the messenger qubit)
- Circuit depth: $n^2\log (n)$
- Input states: random quantum states
- Number of repetitions: 5 for each model
- Convergence criterion: loss value < 0.001
- Maximum iteration: 1500

Metrics collected:
- Average stopping iteration
- Cost function loss landscape
- Gradient variance and Expressibility

## Running the Code
### Step 0
Please install uv
```bash
# mac and linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# more information see uv website
https://docs.astral.sh/uv/getting-started/installation/#__tabbed_1_1
```
### Step 1
```bash
# first to clone this repo and synchronize all the necessary package
git clone https://github.com/AARC-lab/DCAS_2026_QLINK.git
cd QLINK
uv venv --python 3.12
source .venv/bin/activate
uv sync
uv build
```
### Step 2
```bash
# Make the script executable
chmod +x scripts/run_main.sh
```
### Step 3
```bash
# To run in the background
bash scripts/run_main.sh 
```
This will:
- train all models for different numbers of qubits
- compute expressibility and gradient
- generate loss curves and loss landscapes
- save figures and  data under ```Q-LINK_results/```

## Authors
**Zhehao Yi** - *Algorithm Design, Implementation & Writing*  
**Rahul Bhadani** - *Project Guidance & Supervision*  
If you have any questions, please reach out to **Zhehao Yi** at zhehao.yi@uah.edu
## Citation
If you want to cite our work, we recommand in this way:
```bash
@inproceedings{yi2026qlink,
  author    = {Yi, Z. and Bhadani, R.},
  title     = {Q-LINK: Quantum Layerwise Information Residual Network via Messenger Qubit},
  booktitle = {2026 IEEE 19th Dallas Circuits and Systems Conference (DCAS)},
  year      = {2026},
  month     = {April},
  publisher = {IEEE},
  note      = {To appear}
}
```
## License
[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](https://choosealicense.com/licenses/mit/)
