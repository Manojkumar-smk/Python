import pandas as pd
print(pd.__version__)

insurance_charges = pd.read_csv(filepath_or_buffer='insurance_data.csv')

# print(insurance_charges.head())

##2.numpy - Numerical Operations
import numpy as np
repeated_data = np.repeat(a = insurance_charges, repeats = 2, axis = 0)

insurance_data = pd.DataFrame(data=repeated_data)
# print(insurance_data)

##3. Matplotlib, Seaborn, Plotly - Data Visualization
from matplotlib import pyplot as plt
plt.hist(x=insurance_charges.age)
plt.savefig('age_histogram.png', bbox_inches='tight')
print("Plot saved as age_histogram.png")

## two types of datatypes
#1. Discrete - Countable, can't measure
#2. Continuous - Measurable, have units

import seaborn as sns
sns.boxplot(x=insurance_charges.age)
plt.savefig('age_boxplot.png', bbox_inches='tight') 
print("Plot saved as age_boxplot.png")

import plotly.express as px
fig = px.scatter(data_frame=insurance_charges, x='age', y='charges',
                 color='sex', size='bmi', hover_data=['smoker'])
fig.write_html('age_charges_scatter.html')
print("Plot saved as age_charges_scatter.html")
