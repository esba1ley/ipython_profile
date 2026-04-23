c = get_config()

# c.InteractiveShellApp.gui = 'qt'


c.TerminalIPythonApp.exec_lines = [

    'import numpy as np',
    'import scipy as sp',
    'import sympy as sym',
    'import pandas as pd',
    'import matplotlib.pyplot as plt',
    'import seaborn as sns',
    'plt.ion()',
]

c.TerminalInteractiveShell.banner2 = \
    """Namespaces pre-loaded for convenience:
numpy: np    scipy:  sp    matplotlib.pyplot: plt
sympy: sym   pandas: pd    seaborn: sns
    
Matplotlib plots are interactive to keep prompt active
(plt.ion() has been called).
"""

c.InteractiveShell.colors = 'Linux'