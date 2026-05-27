import numpy as np
import os
from nrsfm_geodesics_depths import totem_nrsfm, plot_3d_structure

# Make sure output directory exists
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)

# Define datasets
datasets = {
    "seq_23": r"data/Seq_23",
    "seq_27": r"data/Seq_27",
    "hulk": r"data/Hulk"
}

for name, path in datasets.items():
    print(f"\n>>> Processing {name.upper()}")
    depths, p_2d, sightlines = totem_nrsfm(path, lam=1.0, k=5, iterations=10)

    # Save data to output/
    np.savetxt(os.path.join(output_dir, f"depths_{name}.txt"), depths)
    np.savetxt(os.path.join(output_dir, f"p2d_{name}.txt"), p_2d.reshape(p_2d.shape[0], -1))
    np.savetxt(os.path.join(output_dir, f"sightlines_{name}.txt"), sightlines.reshape(sightlines.shape[0], -1))

    # Save 3D plot to output/
    plot_3d_structure(
        p_2d, depths, sightlines,
        frame_idx=0,
        save_path=os.path.join(output_dir, f"plot_{name}.png")
    )

    print(f"Saved to output/: depths_{name}.txt, p2d_{name}.txt, sightlines_{name}.txt, plot_{name}.png")
