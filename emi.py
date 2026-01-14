import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ------------------ PARAMETERS ------------------
frames = 300
t = np.linspace(0, 10, frames)

# Magnet motion (simple harmonic motion)
magnet_pos = 5 * np.sin(t)

# Magnetic flux (assumed proportional to magnet position)
flux = magnet_pos

# Induced emf (Faraday's Law)
emf = -np.gradient(flux, t)

# ------------------ FIGURE SETUP ------------------
plt.style.use("dark_background")
fig, axs = plt.subplots(3, 1, figsize=(10, 12), dpi=150)

# Magnet motion plot
axs[0].set_title("Magnet Motion Near Coil")
axs[0].set_xlim(0, frames)
axs[0].set_ylim(-6, 6)
line_mag, = axs[0].plot([], [], lw=3, color="cyan")
axs[0].set_ylabel("Magnet Position")

# Flux plot
axs[1].set_title("Magnetic Flux Through Coil")
axs[1].set_xlim(0, frames)
axs[1].set_ylim(-6, 6)
line_flux, = axs[1].plot([], [], lw=3, color="yellow")
axs[1].set_ylabel("Magnetic Flux")

# EMF plot
axs[2].set_title("Induced EMF (Faraday + Lenz Law)")
axs[2].set_xlim(0, frames)
axs[2].set_ylim(-6, 6)
line_emf, = axs[2].plot([], [], lw=3, color="red")
axs[2].set_ylabel("Induced EMF")
axs[2].set_xlabel("Time")

# ------------------ ANIMATION FUNCTION ------------------
def update(frame):
    x = np.arange(frame)

    line_mag.set_data(x, magnet_pos[:frame])
    line_flux.set_data(x, flux[:frame])
    line_emf.set_data(x, emf[:frame])

    return line_mag, line_flux, line_emf

ani = FuncAnimation(fig, update, frames=frames, interval=40)
plt.tight_layout()
plt.show()
