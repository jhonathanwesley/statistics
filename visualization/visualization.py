# %%
import matplotlib.pyplot as plt
import plotting as pltg


data = [3, 4, 2, 4, 3, 5, 3, 6, 5, 3]

pltg.sns_hist_plot(data)
pltg.hist_plot(data)
plt.hist(x=data)
# %%
