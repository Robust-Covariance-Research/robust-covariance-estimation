"""Covariance par groupes et minimum de variance. python -m experiences.08_multi_actifs"""
import csv
from pathlib import Path

import numpy as np
from sklearn.covariance import LedoitWolf
from threadpoolctl import threadpool_limits

COLONNES = ("d n rho loi repetitions methode frobenius_rel surcroit biais_risque "
            "concentration erreur_type_surcroit q95_surcroit").split()
LOIS = ('normale', 't5', 't3', 'chocs')


def poids(s):
    """Minimum de variance sur le simplexe par ensemble actif, contrôle KKT."""
    s = np.asarray(s, dtype=float)
    if s.ndim != 2 or not len(s) or s.shape[0] != s.shape[1] or not np.isfinite(s).all():
        raise ValueError("Matrice carrée finie attendue")
    d = len(s)
    if not s.any():
        return np.full(d, 1/d)
    # Même tolérance en rendements décimaux et en pourcentage.
    if np.trace(s) <= 0:
        raise ValueError("Trace non positive")
    a = s / (np.trace(s) / d)
    if not np.allclose(a, a.T, atol=1e-12, rtol=1e-12) or np.linalg.eigvalsh(a)[0] < -1e-10:
        raise ValueError("Covariance symétrique positive attendue")
    a += np.eye(d) * 1e-10
    actif = np.ones(d, dtype=bool)
    w = np.zeros(d)
    for _ in range(5*d):
        # Sur les actifs retenus, la solution est proportionnelle à A^-1 1.
        w.fill(0)
        w[actif] = np.linalg.solve(a[np.ix_(actif, actif)], np.ones(actif.sum()))
        w /= w.sum()
        if w.min() < 0:
            actif[w < 0] = False
            continue
        # Un actif exclu peut encore réduire la variance marginale.
        g = a @ w
        if w @ g - g.min() < 1e-9:
            return w
        actif[g.argmin()] = True
    return _poids_pas_limite(a)


def _poids_pas_limite(a):
    """En cas de cycle, avancer jusqu'au premier poids nul en restant admissible."""
    d = len(a)
    w = np.full(d, 1/d)
    actif = np.ones(d, dtype=bool)
    for _ in range(10*d):
        cible = np.zeros(d)
        cible[actif] = np.linalg.solve(a[np.ix_(actif, actif)], np.ones(actif.sum()))
        cible /= cible.sum()
        negatif = cible < 0
        if negatif.any():
            pas = np.full(d, np.inf)
            pas[negatif] = w[negatif] / (w[negatif] - cible[negatif])
            i = pas.argmin()
            w += pas[i] * (cible - w)
            w[i] = 0
            actif[i] = False
            continue
        w = cible
        g = a @ w
        if w @ g - g.min() < 1e-9:
            return w
        actif[g.argmin()] = True
    raise ArithmeticError("Optimum non vérifié")


def estimateurs(x):
    """Calculer une seule fois les différences communes aux cinq seuils."""
    x = np.asarray(x, dtype=float)
    if x.ndim != 2 or min(x.shape) < 2 or not np.isfinite(x).all():
        raise ValueError("Au moins deux observations et deux actifs finis")
    yield 'Empirique', np.cov(x.T)
    yield 'Ledoit-Wolf', LedoitWolf().fit(x).covariance_
    i, j = np.triu_indices(len(x), 1)
    z = x[i] - x[j]
    q = np.sum(z*z, axis=1)/2
    mediane = np.median(q)
    for k in (.5, 1, 3, 6, 12):
        p = np.minimum(1, k*mediane/np.maximum(q, 1e-30))
        s = (z.T*p) @ z / (2*len(z))
        for alpha in (0, .25, .5, .75):
            yield f'T{k}_diag{alpha}', (1-alpha)*s + alpha*np.diag(s.diagonal())


def cible(d, rho):
    """Cinq groupes au maximum, corrélation interne majorée de 0,25."""
    if d < 2 or not 0 <= rho < .75:
        raise ValueError("Il faut d >= 2 et 0 <= rho < 0,75")
    vol = np.linspace(.6, 1.6, d)
    groupe = np.arange(d) % 5
    corr = rho + .25*(groupe[:, None] == groupe) + (.75-rho)*np.eye(d)
    return corr * np.outer(vol, vol)


def experience(d, n, rho, loi, repetitions=30, graine=2026):
    if loi not in LOIS or n < 2 or repetitions < 2:
        raise ValueError("Vérifier la loi, n >= 2 et répétitions >= 2")
    sigma = cible(d, rho)
    rng = np.random.default_rng([graine, d, n, int(100*rho)])
    racine = np.linalg.cholesky(sigma)
    oracle = poids(sigma)
    optimal = oracle @ sigma @ oracle
    mesures = {}
    for _ in range(repetitions):
        x = rng.standard_normal((n,d)) @ racine.T
        if loi in ('t3', 't5'):
            nu = int(loi[1])
            x *= np.sqrt((nu-2)/rng.chisquare(nu, (n,1)))
        elif loi == 'chocs':
            x[:,0] += 8*np.sqrt(sigma[0,0])*rng.choice([-1,0,1], n, p=[.025,.95,.025])
        for nom, s in estimateurs(x):
            w = poids(s)
            risque = w @ sigma @ w
            mesures.setdefault(nom, []).append((
                np.linalg.norm(s-sigma)/np.linalg.norm(sigma),
                risque/optimal-1, w @ s @ w/risque-1, w @ w))
    for nom, valeurs in mesures.items():
        v = np.array(valeurs)
        yield [d,n,rho,loi,repetitions,nom,*v.mean(axis=0),
               v[:,1].std(ddof=1)/np.sqrt(repetitions), np.quantile(v[:,1], .95)]


def exporter(dossier):
    with threadpool_limits(1), (dossier / '08_dimensions.csv').open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(COLONNES)
        for d in (5, 10, 20, 50, 100):
            for n in (60, 120):
                for rho in (.05, .45):
                    for loi in LOIS:
                        writer.writerows(experience(d,n,rho,loi))
                f.flush()
                print(d,n,flush=True)
    with threadpool_limits(1), (dossier / '08_controle_t3.csv').open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(COLONNES)
        for rho in (.05, .45):
            writer.writerows(experience(20, 60, rho, 't3', 200, 2027))


if __name__ == '__main__':
    exporter(Path(__file__).resolve().parents[1] / 'docs')
