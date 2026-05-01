import numpy as np
import matplotlib.pyplot as plt

# =========================
# PHYSICAL CONSTANTS
# =========================

G = 6.67430e-11  # gravitational constant
M_EARTH = 5.972e24  # Earth mass (kg)
R_EARTH = 6371000  # Earth radius (m)

# =========================
# SIMULATION PARAMETERS
# =========================

dt = 1.0
steps = 8000

# =========================
# ORBIT SIMULATION FUNCTION
# =========================

def simulate_orbit(initial_velocity, altitude=7000000):
    """
    Simulates satellite orbit around Earth using Euler integration.
    """
    position = np.array([altitude, 0.0])
    velocity = np.array([0.0, initial_velocity])

    trajectory = []

    for _ in range(steps):
        r = np.linalg.norm(position)

        # gravitational acceleration
        acceleration = -G * M_EARTH / (r**3) * position

        # Euler integration
        velocity = velocity + acceleration * dt
        position = position + velocity * dt

        trajectory.append(position.copy())

    return np.array(trajectory)

# =========================
# VISUALIZATION SETUP
# =========================

plt.figure(figsize=(10, 10))
ax = plt.gca()

# Space background
ax.set_facecolor("black")
plt.gcf().patch.set_facecolor("black")

# Add stars (random background points)
np.random.seed(42)
stars_x = np.random.uniform(-1e7, 1e7, 300)
stars_y = np.random.uniform(-1e7, 1e7, 300)
plt.scatter(stars_x, stars_y, color="white", s=0.5, alpha=0.6)

# =========================
# MULTIPLE ORBITS
# =========================

velocities = [7000, 7500, 8200]
colors = ["cyan", "yellow", "red"]

for v, c in zip(velocities, colors):
    traj = simulate_orbit(v)

    # orbit line
    plt.plot(
        traj[:, 0],
        traj[:, 1],
        color=c,
        linewidth=1.2,
        label=f"Velocity = {v} m/s"
    )

# =========================
# EARTH
# =========================

earth = plt.Circle(
    (0, 0),
    R_EARTH,
    color="blue",
    alpha=0.9
)

ax.add_patch(earth)

# Earth glow effect (simple visual enhancement)
earth_glow = plt.Circle(
    (0, 0),
    R_EARTH * 1.05,
    color="blue",
    alpha=0.15
)

ax.add_patch(earth_glow)

# =========================
# FINAL STYLING
# =========================

plt.title("2D Satellite Orbit Simulation", color="white", fontsize=14)
plt.xlabel("X position (m)", color="white")
plt.ylabel("Y position (m)", color="white")

plt.legend()

plt.axis("equal")
plt.grid(color="gray", linestyle="--", linewidth=0.3, alpha=0.5)

# =========================
# SAVE OUTPUT
# =========================

plt.savefig("orbit_multi.png", dpi=300, facecolor="black")

print("Simulation complete.")
print("Output saved: orbit_multi.png")

# =========================
# NOTE FOR FUTURE EXPANSION
# =========================
# This simulation is modular and can be extended:
# - Add multiple planets
# - Add moons and spacecraft
# - Implement RK4 integration for higher accuracy
# - Add interactive controls (velocity, position, mass)
# - Extend to 3D orbital mechanics
