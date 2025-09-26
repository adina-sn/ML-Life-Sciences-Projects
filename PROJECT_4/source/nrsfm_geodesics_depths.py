# A SOLUTION TO THE NRSFM PROBLEM
# Alternating between geodesics and depths

import numpy as np
import os
from glob import glob
from sklearn.neighbors import NearestNeighbors
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# 1. Load Data 
def load_keypoints(folder):
    files = sorted(glob(os.path.join(folder, "Points2D_*.txt")))
    frames = [np.loadtxt(f, delimiter=',').reshape(-1, 2) for f in files]
    return np.array(frames)

def load_intrinsics(path):
    return np.loadtxt(path, delimiter=',')

# 2. Back-project to sightlines 
def compute_sightlines(p_2d, K_inv):
    n, m, _ = p_2d.shape
    sightlines = np.zeros((n, m, 3))
    for i in range(n):
        for j in range(m):
            p_h = np.append(p_2d[i, j], 1)
            ray = K_inv @ p_h
            sightlines[i, j] = ray / np.linalg.norm(ray)
    return sightlines

#3. Build k-NN graph 
def build_nn_graph(p_ref, k):
    nbrs = NearestNeighbors(n_neighbors=k+1).fit(p_ref)
    _, indices = nbrs.kneighbors(p_ref)
    return [list(idx[1:]) for idx in indices]

#  4. Update geodesics 
def update_geodesics(depths, sightlines, nn_graph):
    n, m = depths.shape
    dists = np.zeros((m, m))
    for j in range(m):
        for q in nn_graph[j]:
            terms = []
            for i in range(n):
                a, b = depths[i, j], depths[i, q]
                dot = np.dot(sightlines[i, j], sightlines[i, q])
                terms.append((a**2 + b**2 - 2 * a * b * dot))
            mean_term = np.mean(terms)
            mean_term = max(mean_term, 0)
            dists[j, q] = np.sqrt(mean_term)
    return dists

# 5. Update depths (Eqs. 9–11)
def update_depths(depths, geodesics, sightlines, nn_graph, lam=1.0):
    new_depths = depths.copy()
    n, m = depths.shape
    for i in range(n):
        for j in range(m):
            sum_grad = 0
            for q in nn_graph[j]:
                b = depths[i, q]
                dot = np.dot(sightlines[i, j], sightlines[i, q])
                g = (depths[i, j]**2 + b**2 - geodesics[j, q]**2 - 2 * depths[i, j] * b * dot)
                grad = -lam + 2 * g * (2 * depths[i, j] - 2 * b * dot)
                sum_grad += grad
            new_depths[i, j] -= 0.001 * sum_grad
            new_depths[i, j] = max(new_depths[i, j], 0)
    return new_depths

# 6. Plot 3D Reconstruction
def plot_3d_structure(p_2d, depths, sightlines, frame_idx=0, save_path=None):
    points_3d = []
    for j in range(p_2d.shape[1]):
        pt_3d = depths[frame_idx, j] * sightlines[frame_idx, j]
        points_3d.append(pt_3d)
    points_3d = np.array(points_3d)

    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection='3d')
    ax.scatter(points_3d[:, 0], points_3d[:, 1], points_3d[:, 2], c='g', s=50)
    ax.set_title(f"Reconstructed 3D Structure (Frame {frame_idx})")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")

    if save_path:
        plt.savefig(save_path)
        plt.close()
    else:
        plt.show()

# 7. Full NRSfM Pipeline
def totem_nrsfm(seq_folder, lam=1.0, k=5, iterations=10):
    p_2d = load_keypoints(seq_folder)
    K = load_intrinsics(os.path.join(seq_folder, "K.txt"))
    K_inv = np.linalg.inv(K)

    sightlines = compute_sightlines(p_2d, K_inv)
    nn_graph = build_nn_graph(p_2d[0], k)
    depths = np.ones((p_2d.shape[0], p_2d.shape[1]))

    for r in range(iterations):
        print(f"Iteration {r+1}")
        geodesics = update_geodesics(depths, sightlines, nn_graph)
        depths = update_depths(depths, geodesics, sightlines, nn_graph, lam)

    return depths, p_2d, sightlines
