# Spin-qubit coherence in Ge/Si heterostructures

![Numerical result from the default laboratory configuration](assets/cover.png)

## Interactive numerical laboratory

**Spin-qubit coherence laboratory** — a local computational application with parameter controls, calculated metrics, numerical plots and JSON export. Results are derived from the documented model and are not experimental observations.

~~~bash
python -m pip install numpy scipy
python lab.py
~~~

Open http://127.0.0.1:8000. Run the independent reference tests with `python -m unittest discover -s tests -p test_lab.py -v`. Read [the derivation, benchmarks and model limitations](docs/MATHEMATICS.md). The server binds to loopback only.

## Original project and validation record

A phenomenological rotating-frame two-level model motivated by hole-spin experiments. It is not a material-specific Hamiltonian, device fit, or validated reproduction of literature results. Angular frequencies are rad/s and times are seconds. The Rabi drive is constant in the resonant rotating frame, H=Omega_R X/2. With no relaxation the modeled exponential Ramsey contrast is exp(-t/T2*) cos(delta t), not exp(-2t/T2*). Separate relaxation toward spin up (chosen ground state) adds gamma_relax/2 to the transverse decay. Real inhomogeneous decay may be nonexponential; this model deliberately assumes exponential pure dephasing.

Install `python -m pip install -e .`; run `python -m unittest discover -s tests -v`. The corrected simulator uses a SciPy affine Bloch propagator; older QuTiP figures are superseded. No magnetic-field/material-specific sweep or experimental agreement is asserted.
