# Visualization of Output Tracking and Control Signal (The code is same for all models)
# 1. For SISO system:
plt.figure(figsize=(12, 6))

# Compare system output (MPC vs NN)
plt.subplot(2, 1, 1)
plt.plot(y_mpc, label="MPC Output", linestyle='--')
plt.plot(y_nn, label="NN Output", linestyle='-.')
plt.plot(r, label="Reference", linestyle=':')
plt.xlabel("Time Steps")
plt.ylabel("Output")
plt.legend()
plt.title("MPC vs. NN Output Tracking (SISO)")

# Compare control signals (MPC vs NN)
plt.subplot(2, 1, 2)
plt.plot(u_mpc, label="MPC Control Signal", linestyle='--')
plt.plot(u_rnn, label="NN Control Signal", linestyle='-.')
plt.xlabel("Time Steps")
plt.ylabel("Control Input")
plt.legend()
plt.title("MPC vs. RNN Control Signal (SISO)")

plt.tight_layout()
plt.show()

#-----------------------------------------------------------------------------------------------------------------------------

#2. For MIMO Syetem:
plt.figure(figsize=(12, 6))

# Compare system outputs (MPC vs NN)
plt.subplot(2, 1, 1)
plt.plot(ym_mpc[0, :], label="MPC Output 1", linestyle='--')
plt.plot(Y_nn[0, :], label="NN Output 1", linestyle='-.')
plt.plot(ym_mpc[1, :], label="MPC Output 2", linestyle='--')
plt.plot(Y_nn[1, :], label="NN Output 2", linestyle='-.')
plt.plot(rm[:, 0], label="Reference 1", linestyle=':')
plt.plot(rm[:, 1], label="Reference 2", linestyle=':')
plt.xlabel("Time Steps")
plt.ylabel("Output")
plt.legend()
plt.title("MPC vs. FNN Output Tracking (MIMO)")

# Compare control signals (MPC vs NN)
plt.subplot(2, 1, 2)
plt.plot(um_mpc[0, :], label="MPC Control Signal 1", linestyle='--')
plt.plot(U_nn[0, :], label="FNN Control Signal 1", linestyle='-.')
plt.plot(um_mpc[1, :], label="MPC Control Signal 2", linestyle='--')
plt.plot(U_nn[1, :], label="NN Control Signal 2", linestyle='-.')
plt.xlabel("Time Steps")
plt.ylabel("Control Input")
plt.legend()
plt.title("MPC vs. NN Control Signal (MIMO)")

plt.tight_layout()
plt.show()