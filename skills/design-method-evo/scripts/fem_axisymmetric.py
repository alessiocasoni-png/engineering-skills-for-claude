"""
Axisymmetric (r, z) FEM with scikit-fem: linear elastic and compressible neo-Hookean
at large strain (total Lagrangian, Newton with load steps).

Typical use: rollers, elastomer seals and gaskets, sleeves, bushings.
Geometry generated in code (rectangular or composite section). No STEP import.

Install:    pip install --break-system-packages scikit-fem scipy
Self-test:  python fem_axisymmetric.py --collaudo

Recommended consistent units: mm, N, MPa.
Symmetry axis: r = 0. Coordinate x[0] = r, x[1] = z.
Returned reaction forces refer to 2*pi radians (full ring).
Note: function names and inline comments are in Italian (translation planned).
"""
import argparse
import numpy as np
from skfem import (MeshTri, Basis, FacetBasis, ElementVector, ElementTriP2,
                   BilinearForm, LinearForm, asm, solve, condense)

# ----------------------------------------------------------------------------- cinematica

def _kin(grad, val, r):
    """Restituisce la matrice 3x3 [[dr r, dz r, 0], [dr z, dz z, 0], [0, 0, ur/r]]."""
    z = np.zeros_like(grad[0, 0])
    return np.array([[grad[0, 0], grad[0, 1], z],
                     [grad[1, 0], grad[1, 1], z],
                     [z, z, val[0] / r]])


def _inv_T(F):
    Fm = np.moveaxis(F, (0, 1), (-2, -1))
    inv = np.linalg.inv(Fm)
    return np.moveaxis(np.swapaxes(inv, -1, -2), (-2, -1), (0, 1))


def _ddot(A, B):
    return np.einsum("ij...,ij...->...", A, B)


def _mat(A, B):
    return np.einsum("ik...,kj...->ij...", A, B)


def lame(E, nu):
    return E / (2 * (1 + nu)), E * nu / ((1 + nu) * (1 - 2 * nu))


# ----------------------------------------------------------------------------- forme deboli

def forme_neohooke(mu, lam):
    """Residuo e tangente per W = mu/2 (I1-3) - mu lnJ + lam/2 (lnJ)^2."""

    def stato(w):
        U = w["prev"]
        F = np.eye(3)[:, :, None, None] + _kin(U.grad, U, w.x[0])
        Fi_T = _inv_T(F)
        J = np.linalg.det(np.moveaxis(F, (0, 1), (-2, -1)))
        return F, Fi_T, np.log(J)

    @BilinearForm
    def tangente(u, v, w):
        F, Fi_T, lnJ = stato(w)
        dFu = _kin(u.grad, u, w.x[0])
        dFv = _kin(v.grad, v, w.x[0])
        Fi = np.swapaxes(Fi_T, 0, 1)
        dP = (mu * dFu
              + (mu - lam * lnJ) * _mat(_mat(Fi_T, np.swapaxes(dFu, 0, 1)), Fi_T)
              + lam * np.einsum("ii...", _mat(Fi, dFu)) * Fi_T)
        return _ddot(dP, dFv) * w.x[0]

    @LinearForm
    def residuo(v, w):
        F, Fi_T, lnJ = stato(w)
        P = mu * (F - Fi_T) + lam * lnJ * Fi_T
        return _ddot(P, _kin(v.grad, v, w.x[0])) * w.x[0]

    return tangente, residuo


def forme_lineari(mu, lam):
    """Elasticita lineare assialsimmetrica (tangente neo-Hooke in configurazione indeformata)."""

    @BilinearForm
    def rigidezza(u, v, w):
        e_u = _kin(u.grad, u, w.x[0])
        e_v = _kin(v.grad, v, w.x[0])
        s = mu * (e_u + np.swapaxes(e_u, 0, 1)) + lam * np.einsum("ii...", e_u) * np.eye(3)[:, :, None, None]
        return _ddot(s, e_v) * w.x[0]

    return rigidezza


# ----------------------------------------------------------------------------- mesh e utilita

def mesh_rettangolo(r0, r1, z0, z1, nr, nz):
    return MeshTri.init_tensor(np.linspace(r0, r1, nr + 1), np.linspace(z0, z1, nz + 1))


def newton_neohooke(mesh, mu, lam, vincoli, passi=10, tol=1e-9, it_max=25, verbose=False):
    """
    vincoli: funzione(basis, u, s) -> (D, valori) con D indici dei dof vincolati e
             valori imposti al fattore di carico s in [0, 1].
    Restituisce basis, u, storia [(s, iterazioni, norma)].
    """
    basis = Basis(mesh, ElementVector(ElementTriP2()))
    tangente, residuo = forme_neohooke(mu, lam)
    u = basis.zeros()
    storia = []
    for k in range(1, passi + 1):
        s = k / passi
        D, val = vincoli(basis, u, s)
        for it in range(it_max):
            w = basis.interpolate(u)
            K = asm(tangente, basis, prev=w)
            R = asm(residuo, basis, prev=w)
            # predittore consistente: l'incremento imposto entra nella soluzione lineare,
            # cosi il tangente distribuisce lo spostamento su tutto il dominio
            x = np.zeros_like(u)
            x[D] = val - u[D]
            du = solve(*condense(K, -R, D=D, x=x))
            u += du
            n = np.linalg.norm(du) / max(np.linalg.norm(u), 1e-30)
            if n < tol:
                break
        storia.append((s, it + 1, n))
        if verbose:
            print(f"  passo {k}/{passi}: {it + 1} iterazioni, |du|/|u| = {n:.1e}")
        if n >= tol:
            raise RuntimeError(f"Newton non converge al passo {k}: aumenta i passi o rivedi i vincoli")
    return basis, u, storia


def forza_reazione_neohooke(basis, u, mu, lam, D_comp):
    _, residuo = forme_neohooke(mu, lam)
    R = asm(residuo, basis, prev=basis.interpolate(u))
    return 2 * np.pi * R[D_comp].sum()


# ----------------------------------------------------------------------------- collaudi

def collaudo_lame(n=1):
    """Cilindro spesso in deformazione piana, pressione interna: confronto con Lame."""
    a, b, p, E, nu = 10.0, 20.0, 10.0, 210e3, 0.3
    mu, lam = lame(E, nu)
    mesh = mesh_rettangolo(a, b, 0.0, 2.0, 8 * n, 2 * n)
    basis = Basis(mesh, ElementVector(ElementTriP2()))
    K = asm(forme_lineari(mu, lam), basis)
    fb = FacetBasis(mesh, basis.elem, facets=mesh.facets_satisfying(lambda x: np.isclose(x[0], a)))

    @LinearForm
    def press(v, w):
        return p * v[0] * w.x[0]

    f = asm(press, fb)
    D = basis.get_dofs(lambda x: np.isclose(x[1], 0.0) | np.isclose(x[1], 2.0)).all("u^2")
    u = solve(*condense(K, f, D=D))
    ur_fem = (basis.probes(np.array([[a, b], [1.0, 1.0]])) @ u)[:2]
    ur_ex = lambda r: (1 + nu) / E * a**2 * p / (b**2 - a**2) * ((1 - 2 * nu) * r + b**2 / r)
    return [(r, uf, ur_ex(r)) for r, uf in zip((a, b), ur_fem)]


def _uniassiale_esatto(lz, mu, lam):
    from scipy.optimize import brentq
    Prr = lambda lr: mu * (lr - 1 / lr) + lam * np.log(lr * lr * lz) / lr
    lr = brentq(Prr, 0.5, 2.0)
    lnJ = np.log(lr * lr * lz)
    Pzz = mu * (lz - 1 / lz) + lam * lnJ / lz
    return lr, Pzz


def collaudo_neohooke(compressione=0.30, nu=0.45, n=1):
    """Disco in gomma, compressione omogenea con appoggi scorrevoli: confronto con soluzione esatta."""
    R, H, E = 10.0, 10.0, 5.0
    mu, lam = lame(E, nu)
    mesh = mesh_rettangolo(0.0, R, 0.0, H, 4 * n, 4 * n)

    def vincoli(basis, u, s):
        d_axis = basis.get_dofs(lambda x: np.isclose(x[0], 0.0)).all("u^1")
        d_bot = basis.get_dofs(lambda x: np.isclose(x[1], 0.0)).all("u^2")
        d_top = basis.get_dofs(lambda x: np.isclose(x[1], H)).all("u^2")
        D = np.concatenate([d_axis, d_bot, d_top])
        val = np.concatenate([np.zeros(len(d_axis) + len(d_bot)), np.full(len(d_top), -s * compressione * H)])
        return D, val

    basis, u, storia = newton_neohooke(mesh, mu, lam, vincoli, passi=6)
    d_top = basis.get_dofs(lambda x: np.isclose(x[1], H)).all("u^2")
    Fz_fem = forza_reazione_neohooke(basis, u, mu, lam, d_top)
    ur_fem = (basis.probes(np.array([[R], [H / 2]])) @ u)[0]
    lr, Pzz = _uniassiale_esatto(1 - compressione, mu, lam)
    return {"Fz_fem": Fz_fem, "Fz_esatta": Pzz * np.pi * R**2,
            "ur_fem": ur_fem, "ur_esatto": (lr - 1) * R,
            "iterazioni": [h[1] for h in storia]}


def esempio_incollato(compressione=0.20, nu=0.45, livelli=(1, 2, 4)):
    """
    Disco in gomma incollato a due piastre rigide (caso reale di rulli e tamponi):
    studio di convergenza della mesh sulla forza di compressione.
    """
    R, H, E = 10.0, 5.0, 5.0
    mu, lam = lame(E, nu)
    risultati = []
    for n in livelli:
        mesh = mesh_rettangolo(0.0, R, 0.0, H, 4 * n, 2 * n)

        def vincoli(basis, u, s):
            d_axis = basis.get_dofs(lambda x: np.isclose(x[0], 0.0)).all("u^1")
            bot = basis.get_dofs(lambda x: np.isclose(x[1], 0.0))
            top = basis.get_dofs(lambda x: np.isclose(x[1], H))
            D = np.concatenate([d_axis, bot.all("u^1"), bot.all("u^2"), top.all("u^1"), top.all("u^2")])
            val = np.zeros(len(D))
            val[-len(top.all("u^2")):] = -s * compressione * H
            return D, val

        basis, u, _ = newton_neohooke(mesh, mu, lam, vincoli, passi=8)
        d_top = basis.get_dofs(lambda x: np.isclose(x[1], H)).all("u^2")
        risultati.append((n, basis.N, abs(forza_reazione_neohooke(basis, u, mu, lam, d_top))))
    return risultati


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--collaudo", action="store_true")
    a = ap.parse_args()
    if a.collaudo:
        print("1) Lame, cilindro spesso a=10 b=20 mm, p=10 MPa, acciaio")
        for r, uf, ue in collaudo_lame():
            print(f"   u_r(r={r:.0f}) FEM {uf * 1e3:.4f} um  esatto {ue * 1e3:.4f} um  scarto {abs(uf / ue - 1) * 100:.3f} %")
        print("2) Neo-Hooke, disco R=H=10 mm, E=5 MPa, nu=0.45, compressione 30 %")
        res = collaudo_neohooke()
        print(f"   Forza  FEM {abs(res['Fz_fem']):.2f} N  esatta {abs(res['Fz_esatta']):.2f} N")
        print(f"   u_r bordo FEM {res['ur_fem']:.4f} mm  esatto {res['ur_esatto']:.4f} mm")
        print(f"   iterazioni Newton per passo: {res['iterazioni']}")
        for nu in (0.45, 0.49):
            print(f"3) Disco incollato R=10 H=5 mm, E=5 MPa, nu={nu}, compressione 20 %: convergenza mesh")
            for n, ndof, Fz in esempio_incollato(nu=nu):
                print(f"   livello {n}: {ndof:5d} gdl  forza {Fz:8.1f} N")


if __name__ == "__main__":
    main()
