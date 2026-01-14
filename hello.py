import numpy as np 
import matplotlib.pyplot as plt 
n = 100
image = np.zeros((n, n), dtype=np.uint8)
# image[3:7, 3:7] = 255
for i in range(n):
    image[i,i] = 255
    image[i,n-i-1] = 255
x0 = n/2
y0 = n/2
R = n/2
for x in range(n):
    for y in range(n):
        if (x - x0)**2 + (y - y0)**2 <= R**2:
            image[x,y] = 255

plt.imshow(image, cmap="gray")
plt.title("White Square")
plt.axis("off")
plt.show()