# 🛰 Orbit Simulator

A 2D physics-based satellite orbit simulation using Newtonian gravity.

---

## 🚀 Overview

This project simulates the motion of a satellite around Earth using classical mechanics and numerical integration (Euler method). It visualizes how different initial velocities affect orbital behavior.

---

## 🧠 Physics Model

The simulation is based on Newton’s law of universal gravitation:

F = G * (m1 * m2) / r²

Converted into acceleration:

a = -G * M / r³ * r_vector

---

## 📊 Features

- 2D orbital motion simulation
- Multiple orbital regimes (stable orbit, escape trajectory, decay)
- Earth visualization with glow effect
- Starfield background
- Modular structure for future expansion

---

## 🧩 Future Improvements

This project is designed to be extendable:

- Add multiple planets and moons
- Implement RK4 numerical integration
- Add spacecraft maneuvering (thrusters)
- Extend to 3D orbital mechanics
- Add interactive controls

---

## 🛠 Tech Stack

- Python
- NumPy
- Matplotlib

---

## 📷 Output

Example simulation result:

orbit_multi.png

---

## ▶️ Run Locally

```bash
pip install -r requirements.txt
python3 main.py
