#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg


filename = "screen.png"


filename = "../ressources/screen2.png"



image = np.array(mpimg.imread(filename))
newimage = np.copy(image)
for i in range(1520):
    for j in range(720):
        if (np.sum(newimage[i,j,:-1])>1.5):
            newimage[i,j,0] = 1.
            newimage[i,j,1] = 1.
            newimage[i,j,2] = 1.

plt.imshow(newimage)
plt.show()

