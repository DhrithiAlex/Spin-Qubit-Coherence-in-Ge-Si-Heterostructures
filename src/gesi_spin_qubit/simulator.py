import numpy as np
from scipy.constants import physical_constants,hbar
from scipy.linalg import expm

class GeSiSpinQubitSimulator:
    '''Phenomenological rotating-frame hole-spin model, not material-specific validation.
    Omega_R is angular frequency rad/s; T2_star is a specified pure-dephasing
    exponential time in seconds. Relaxation adds gamma_relax/2 to coherence decay.
    The spin-up state is chosen as the ground state (z=+1).
    '''
    def __init__(self,g_factor=1.5,gamma_relax=0.):
        if not np.isfinite(g_factor) or not np.isfinite(gamma_relax) or gamma_relax<0:raise ValueError("invalid rates")
        self.mu_B=physical_constants["Bohr magneton"][0];self.hbar=hbar
        self.g_factor=g_factor;self.gamma_relax=gamma_relax
    def _trajectory(self,Omega_R,T2_star,duration,n_points,initial,delta=0.):
        if T2_star<=0 or np.isnan(T2_star) or duration<0 or n_points<2:raise ValueError("invalid time")
        # affine Bloch ODE with constant drive (resonant rotating frame).
        a=self.gamma_relax;d=1/T2_star+a/2
        A=np.array([[-d,-delta,0,0],[delta,-d,-Omega_R,0],[0,Omega_R,-a,a],[0,0,0,0]],float)
        t=np.linspace(0,duration,n_points)
        P=expm(A*(t[1]-t[0]));v=np.r_[initial,1.];out=[]
        for _ in t:out.append(v[:3].copy());v=P@v
        return t,np.asarray(out)
    def simulate_rabi(self,Omega_R=2*np.pi*100e6,T2_star=84e-9,duration=400e-9,n_points=3000):
        t,r=self._trajectory(Omega_R,T2_star,duration,n_points,[0.,0.,1.])
        return dict(time=t,p_up=np.clip((1+r[:,2])/2,0,1),sz=r[:,2],Omega_R=Omega_R,T2_star=T2_star)
    def simulate_ramsey(self,T2_star=84e-9,duration=250e-9,n_points=2000,detuning=0.):
        t,r=self._trajectory(0.,T2_star,duration,n_points,[1.,0.,0.],detuning)
        return dict(time=t,contrast=r[:,0])
