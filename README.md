# Spin-qubit coherence in Ge/Si heterostructures

A phenomenological rotating-frame two-level model motivated by hole-spin experiments. It is not a material-specific Hamiltonian, device fit, or validated reproduction of literature results. Angular frequencies are rad/s and times are seconds. The Rabi drive is constant in the resonant rotating frame, H=Omega_R X/2. With no relaxation the modeled exponential Ramsey contrast is exp(-t/T2*) cos(delta t), not exp(-2t/T2*). Separate relaxation toward spin up (chosen ground state) adds gamma_relax/2 to the transverse decay. Real inhomogeneous decay may be nonexponential; this model deliberately assumes exponential pure dephasing.

Install `python -m pip install -e .`; run `python -m unittest discover -s tests -v`. The corrected simulator uses a SciPy affine Bloch propagator; older QuTiP figures are superseded. No magnetic-field/material-specific sweep or experimental agreement is asserted.
