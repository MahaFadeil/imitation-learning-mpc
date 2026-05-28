# Imitation Learning for Model Predictive Control

## Overview
This project investigates neural-network approximation of Model Predictive Control policies for linear SISO and MIMO systems.

## Motivation
MPC provides strong control performance but can be computationally expensive for real-time applications. This project explores whether neural networks can approximate MPC policies while reducing online computation time.

## Methods
- Simulated linear SISO and MIMO systems
- Generated MPC trajectories using CVXPY
- Trained FNN, PNN, and RNN architectures
- Compared learned controllers against classical MPC

## Tools
Python, CVXPY, PyTorch, NumPy, Matplotlib

## Results
- Learned controllers achieved competitive tracking performance
- Neural controllers reduced online computational cost
- Closed-loop behavior was compared visually and quantitatively

## Repository Structure
- `src/`: source code
- `notebooks/`: experiments
- `results/`: figures and plots
- `report/`: thesis summary or abstract

## Author
Maha Mohamed