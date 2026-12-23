from medical_data_visualizer import draw_cat_plot, draw_heat_map
import matplotlib.pyplot as plt

# Categorical Plot
cat_plot = draw_cat_plot()
cat_plot.savefig("catplot.png")
plt.show()

# Heat Map
heat_map = draw_heat_map()
heat_map.savefig("heatmap.png")
plt.show()
