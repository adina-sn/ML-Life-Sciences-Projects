"""
==========================================================================================
This script implements a Shape-from-Template (SfT) 3D reconstruction method based on a 
combination of the following classical works:

1. Brunet, F., Hartley, R., Bartoli, A., Navab, N., & Malgouyres, R. 
   "Monocular template-based reconstruction of smooth and inextensible surfaces."
   ACCV 2010.

2. Chhatkuli, A., Pizarro, D., Collins, T., & Bartoli, A.
   "Inextensible non-rigid structure-from-motion by second-order cone programming."
   IEEE TPAMI, 2017.

Originally implemented by Dilara Kus and adapted by Agniva Sengupta for ZIB SoSe2025.

==========================================================================================
"""

import numpy as np
import os
import matplotlib.pyplot as plt
from optimization import estimate_depths_from_sightlines
from calculate_sightlines import find_sightlines

def main():
    # ------------------------------- SETUP: Paths and Frame Indices ------------------------------- #
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(script_dir, '..'))

    TARGET_FRAME = 10  # Frame to reconstruct
    TEMPLATE_FRAME = 8  # Frame used as template

    # ------------------------------------- LOAD DATA --------------------------------------------- #

    # Camera intrinsic matrix
    camera_matrix = np.loadtxt(os.path.join(project_root, 'data', 'Hulk', 'K.txt'), delimiter=',')

    # Load ground-truth 3D points (Target frame)
    points_3D_path = os.path.join(project_root, 'data', 'HulkGT', f'Points3D_gt_{TARGET_FRAME}.txt')
    points3D_gt = np.loadtxt(points_3D_path, delimiter=',').T

    # Load template 3D points
    template_3D_path = os.path.join(project_root, 'data', 'HulkGT', f'Points3D_gt_{TEMPLATE_FRAME}.txt')
    points3D_template = np.loadtxt(template_3D_path, delimiter=',')

    # Load 2D projections from Target frame
    points_2D_path = os.path.join(project_root, 'data', 'Hulk', f'Points2D_{TARGET_FRAME}.txt')
    points2D = np.loadtxt(points_2D_path, delimiter=',').T

    # ---------------------- COMPUTE SIGHTLINES & RECONSTRUCT 3D POINTS --------------------------- #

    # Estimate unit sightline vectors from 2D points
    sightlines = np.array([find_sightlines(pt, camera_matrix) for pt in points2D])

    # Estimate 3D structure using a sightline-based optimization
    
    #*************** THIS IS WHERE THE CALL TO <estimate_depths_from_sightlines> GOES *************** #

    # ------------------------------- EVALUATION: Error Metrics ------------------------------------ #

    mse = np.mean((X_reconstructed.squeeze() - points3D_gt) ** 2)
    rmse = np.sqrt(mse)
    print(f"Reconstruction RMSE: {rmse:.6f}")

    # --------------------------------- VISUALIZATION: Plotting ----------------------------------- #

    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    ax.scatter(X_reconstructed[:, 0], X_reconstructed[:, 1], X_reconstructed[:, 2],
               c='green', label='Reconstructed Points')
    ax.scatter(points3D_gt[:, 0], points3D_gt[:, 1], points3D_gt[:, 2],
               c='red', alpha=0.5, marker='^', label='Ground Truth')
    ax.set_title("Reconstructed 3D Points vs Ground Truth")
    ax.legend()
    plt.show()

if __name__ == "__main__":
    main()
