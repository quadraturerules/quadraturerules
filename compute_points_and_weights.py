"""Generate quadrature rules on the interval using quadpy."""

import os

import quadpy

# Settings
domain = "interval"
max_order = 10
n_additional_points = 1
id_method = "Q000013"
quadrature_method = quadpy.c1.fejer_1

# Create output directory
OUT_DIR = os.path.join("rules", id_method)
os.makedirs(OUT_DIR, exist_ok=True)

for order in range(max_order + 1):
    # Generate weights and points using quadpy for the given order
    # order n uses n + n_additional_points points
    scheme = quadrature_method(order + n_additional_points) 
    
    lines = []
    for x, w in zip(scheme.points, scheme.weights):
        # Since quadpy considers interval [-1, 1], but quadraturerules.org
        # uses [0, 1] we need to scale the weights by 1/2 and convert the 
        # points to barycentric coordinates
        # x on [-1, 1] equals lam1 - lam0
        lam_1 = float((1 + x) / 2)       
        lam_0 = float((1 - x) / 2)           
        lines.append(f"{lam_0!r} {lam_1!r} | {float(w) / 2!r}")  

    # Save the rules to a file 
    with open(os.path.join(OUT_DIR, f"{domain}-{order}.rule"), "w") as f:
        f.write(f"--\ndomain: {domain}\norder: {order}\n--\n")
        f.write("\n".join(lines) + "\n")