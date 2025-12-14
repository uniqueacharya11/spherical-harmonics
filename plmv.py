
import numpy as np
import matplotlib.pyplot as plt
import math
from scipy.special import sph_harm_y

l_value=0
m_value=0


resolution=100
phi = np.linspace(0,2*np.pi, resolution)
theta = np.linspace(0, np.pi, resolution)

phi,theta= np.meshgrid(phi, theta)
y_lm = sph_harm_y(l_value, m_value, theta, phi)


magnitude=abs(y_lm)
R=magnitude

x = R * np.sin(theta) * np.cos(phi)
y = R * np.sin(theta) * np.sin(phi)
z = R * np.cos(theta)

fig=plt.figure(figsize=(10,8))
ax= fig.add_subplot(111, projection='3d')

surface = ax.plot_surface(
    x, y, z, 
    rstride=1, 
    cstride=1, 
    facecolors=plt.cm.coolwarm(magnitude), # Example coloring scheme
    linewidth=0, 
    antialiased=True,
    alpha=1
)

ax.set_title(f'Spherical Harmonic $Y_{l_value}^{m_value}(\\theta, \\phi)$ Magnitude')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_box_aspect([1,1,1]) # Enforce cubic aspect ratio
plt.colorbar(surface, shrink=0.5, aspect=5, label='Magnitude $|Y_l^m|$')
plt.show()

