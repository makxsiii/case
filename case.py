#место для твоего кода
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('StudentsPerformance .csv')
#df.info()
# Гипотеза:
# посещение подготовительных курсов повышает результаты экзаменов у абитуриентов из
# семей, где оба родителя не имеют высшего образования.
pivot = pd.pivot_table(df, values=['math score','reading score', 'writing score'], index='parental level of education', columns='test preparation course', aggfunc='mean')
pivot.plot(kind= 'barh', grid = True)
plt.show()
''' Гипотеза:
у абитуриентов, принимавших пищу перед экзаменом, результаты экзаменов выше. '''
pivot = pd.pivot_table(df, values=['math score','reading score', 'writing score'], index='lunch', columns='gender', aggfunc='mean')
pivot.plot(kind= 'barh', grid = True)
plt.show()
