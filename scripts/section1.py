#!/usr/bin/env python3
# add import and helper functions here
import numpy as np
if __name__ == "__main__":
    print("this is the code!")
    np.random.seed(42)
    A = np.random.normal(size=(4, 4))
    B = np.random.normal(size=(4, 2))
    print(A@B)

    x = np.random.normal(size=(4, 10))
    sq_norms = np.sum(x**2, axis=1, keepdims=True)  # shape (4,1)

    # Step 2: compute the distance matrix
    D = sq_norms + sq_norms.T - 2 * x @ x.T

    print(D)
