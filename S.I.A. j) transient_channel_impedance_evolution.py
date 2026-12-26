import numpy as np 
import matplotlib.pyplot as plt 

# 1. Formal style configuration (Clean & High Resolution) 
plt.rcParams.update({ 
    'font.size': 11, 
    'axes.labelsize': 11, 
    'axes.titlesize': 11, 
    'xtick.labelsize': 11, 
    'ytick.labelsize': 11, 
    'text.usetex': False, 
    'font.family': 'sans-serif' 
}) 

# 2. Time vector and kinematic invariant generation (from 0 to 383 ns) 
t = np.linspace(0, 383, 1000) 
t_tau = 383.0 

# 3. Mathematical modeling of the baseline curves (Voltage and Current) 
V = 50.0 * (1.0 - (t / t_tau)**1.8) 
I_arc = np.zeros_like(t) 
for i, tk in enumerate(t): 
    if tk <= 325: 
        I_arc[i] = 6.0 + 16.0 * (tk / 325.0)**2 
    else: 
        I_arc[i] = 22.0 * (1.0 - ((tk - 325.0) / (t_tau - 325.0))**0.7) 

# 4. Exact mathematical calculation: Z(t) = R_arc + V(t)/I_arc(t) 
R_arc = 1.0 
Z_plasma = R_arc + (V * 1000.0) / np.maximum(I_arc, 0.1) 

# 5. Graph initialization 
plt.rcParams['savefig.dpi'] = 300
fig, ax = plt.subplots(figsize=(8.0, 5.5), dpi=100) 

# Background shading in light colors for each Phase (Temporal zoning)
# alpha=0.9 provides a soft pastel tone that integrates well without overlapping the curve
ax.axvspan(0, 250, color='#f1f3f5', alpha=0.9, label='Phase 1: High Impedance')
ax.axvspan(250, 330, color='#e8f4fd', alpha=0.9, label='Phase 2: Transfer')
ax.axvspan(330, 383, color='#fff5f5', alpha=0.9, label='Phase 3: Total Collapse')

# Main plasma impedance plot on a semilogarithmic scale
ax.semilogy(t, Z_plasma, color='#1f77b4', linewidth=2.5, 
            label=r'$Z_{plasma}(t) = R_{arc} + \frac{V(t)}{I_{arc}(t)}$') 

# Dashed vertical lines delimiting phase changes
ax.axvline(x=250, color='#666666', linestyle='--', linewidth=1.2)
ax.axvline(x=330, color='#666666', linestyle='--', linewidth=1.2)

# Dotted vertical asymptote of the final ballistic collapse at 383 ns
ax.axvline(x=383, color='black', linestyle=':', linewidth=1.5, 
           label=r'Transit $\tau = 383$ ns') 

# Static text labels integrated above each zone for clean identification
ax.text(125, 6300, 'Phase 1', color='#495057', fontsize=10, weight='bold', ha='center')
ax.text(290, 6300, 'Phase 2', color='#1864ab', fontsize=10, weight='bold', ha='center')
ax.text(356, 6300, 'Phase 3', color='#c92a2a', fontsize=10, weight='bold', ha='center')

# 6. Technical formatting of axes, grid, and labels 
ax.set_xlabel('Elapsed Time, t [ns]', fontweight='bold', labelpad=8) 
ax.set_ylabel('Plasma Impedance, $Z_{plasma}(t)$ [$\Omega$]', fontweight='bold', labelpad=8) 
ax.set_title('Transient Channel Impedance Evolution (UHV)', pad=15, fontweight='bold') 

ax.grid(True, which="both", linestyle=':', alpha=0.4)

# Move the legend to the BOTTOM LEFT to take advantage of the clear space
ax.legend(loc='lower left', framealpha=0.95, facecolor='white', edgecolor='#e2e8f0') 

# Adjust X-axis limits to provide visual margin after the impact 
ax.set_xlim(0, 410) 
plt.tight_layout() 
plt.show()
