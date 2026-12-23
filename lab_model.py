import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/"src"))
import numpy as np
def number(label,default,lo,hi,step=None,integer=False):
    return dict(label=label,default=default,min=lo,max=hi,step=step,integer=integer)
def choice(label,default,choices):return dict(label=label,default=default,choices=choices)
def series(name,x,y):return dict(name=name,x=np.asarray(x,float).tolist(),y=np.asarray(y,float).tolist())
def result(metrics,xlabel,ylabel,curves,note):return dict(metrics=metrics,plot=dict(xlabel=xlabel,ylabel=ylabel,series=curves),note=note)

from gesi_spin_qubit.simulator import GeSiSpinQubitSimulator
TITLE="Spin-qubit coherence laboratory"
DESCRIPTION="Explore rotating-frame Rabi and Ramsey signals with specified relaxation and dephasing."
PARAMS={"mode":choice("Experiment","Ramsey",["Ramsey","Rabi"]),"duration":number("Duration (ns)",250,10,600,10),"t2":number("Pure dephasing time (ns)",84,10,1000,1),"t1":number("Relaxation time (ns)",1000,100,10000,100),"frequency":number("Drive / detuning (MHz)",10,0,100,1)}
def run(mode,duration,t2,t1,frequency):
    sim=GeSiSpinQubitSimulator(gamma_relax=1/(t1*1e-9))
    dt=duration*1e-9;omega=2*np.pi*frequency*1e6
    if mode=="Ramsey":
        r=sim.simulate_ramsey(t2*1e-9,dt,401,omega);y=r["contrast"];t=r["time"]
        envelope=np.exp(-t*(1/(t2*1e-9)+1/(2*t1*1e-9)));curves=[series("Ramsey contrast",t*1e9,y),series("Decay envelope",t*1e9,envelope)]
    else:
        r=sim.simulate_rabi(omega,t2*1e-9,dt,401);y=r["p_up"];t=r["time"];curves=[series("Ground-state population",t*1e9,y)]
    return result({"Final signal":float(y[-1]),"Effective T2 (ns)":1/(1/t2+1/(2*t1))},"Time (ns)","Contrast / population",curves,"Phenomenological spin model; T2 input denotes pure exponential dephasing. No material-specific prediction or measured Ge/Si device parameters.")
def verify():
    sim=GeSiSpinQubitSimulator(gamma_relax=1e6)
    r=sim.simulate_ramsey(84e-9,250e-9,101,2*np.pi*10e6);t=r["time"]
    assert np.allclose(r["contrast"],np.exp(-t*(1/84e-9+.5e6))*np.cos(2*np.pi*10e6*t),atol=1e-10)
    r=GeSiSpinQubitSimulator().simulate_rabi(2*np.pi*10e6,np.inf,100e-9,101)
    assert np.allclose(r["p_up"],(1+np.cos(2*np.pi*10e6*r["time"]))/2,atol=1e-10)
