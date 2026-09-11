import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df_idvg_def = pd.read_csv("E10_IdVg_5.csv")    # Default baseline
df_idvg_tox = pd.read_csv("E10_IdVg_5.5.csv")  # tox variation (n=17)
df_idvg_qf  = pd.read_csv("E10_IdVg_Q.csv")    # Qf variation (n=17)

# Extract VGS and ID columns
vgs_def = df_idvg_def['gate OuterVoltage'].values
id_vg_def = np.abs(df_idvg_def['drain TotalCurrent'].values)

vgs_tox = df_idvg_tox['gate OuterVoltage'].values
id_vg_tox = np.abs(df_idvg_tox['drain TotalCurrent'].values)

vgs_qf = df_idvg_qf['gate OuterVoltage'].values
id_vg_qf = np.abs(df_idvg_qf['drain TotalCurrent'].values)

# Plot Figure 1
plt.figure(figsize=(8, 5))
plt.plot(vgs_def, id_vg_def * 1e3, 'k-', linewidth=2, label=r'Default ($t_{ox}=5$ nm, $Q_f=0$)')  # mA/um[cite: 2]
plt.plot(vgs_tox, id_vg_tox * 1e3, 'b--', linewidth=2, label=r'$t_{ox}$ Variation ($n=17$)')
plt.plot(vgs_qf, id_vg_qf * 1e3, 'r-.', linewidth=2, label=r'$Q_f$ Variation ($n=17$)')

plt.xlabel(r'Gate Voltage $V_{GS}$ (V)')
plt.ylabel(r'Drain Current $I_D$ (mA/$\mu$m)')
plt.title(r'$I_D - V_{GS}$ Transfer Characteristics Superimposed')
plt.ylim(bottom=0)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()

plt.tight_layout()
plt.savefig("e10_idvg_single_plot.png", dpi=350)
plt.show()

# =============================================================================
# FIGURE 2: ID - VDS OUTPUT CHARACTERISTIC (SUPERIMPOSED)
# =============================================================================

# Load CSV files for ID - VDS
df_idvd_def = pd.read_csv("E10_IdVd_5.csv")    # Default baseline[cite: 2, 4]
df_idvd_tox = pd.read_csv("E10_IdVd_5.5.csv")  # tox variation (n=17)[cite: 2, 4]
df_idvd_qf  = pd.read_csv("E10_IdVd_Q.csv")    # Qf variation (n=17)[cite: 2, 4]

# Extract VDS and ID columns
vds_def = df_idvd_def['drain OuterVoltage'].values
id_vd_def = np.abs(df_idvd_def['drain TotalCurrent'].values)

vds_tox = df_idvd_tox['drain OuterVoltage'].values
id_vd_tox = np.abs(df_idvd_tox['drain TotalCurrent'].values)

vds_qf = df_idvd_qf['drain OuterVoltage'].values
id_vd_qf = np.abs(df_idvd_qf['drain TotalCurrent'].values)

# Plot Figure 2
plt.figure(figsize=(8, 5))
plt.plot(vds_def, id_vd_def * 1e3, 'k-', linewidth=2, label=r'Default ($t_{ox}=5$ nm, $Q_f=0$)')  # mA/um[cite: 2]
plt.plot(vds_tox, id_vd_tox * 1e3, 'b--', linewidth=2, label=r'$t_{ox}$ Variation ($n=17$)')
plt.plot(vds_qf, id_vd_qf * 1e3, 'r-.', linewidth=2, label=r'$Q_f$ Variation ($n=17$)')

plt.xlabel(r'Drain Voltage $V_{DS}$ (V)')
plt.ylabel(r'Drain Current $I_D$ (mA/$\mu$m)')
plt.title(r'$I_D - V_{DS}$ Output Characteristics Superimposed')
plt.ylim(bottom=0)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()

plt.tight_layout()
plt.savefig("e10_idvd_single_plot.png", dpi=350)