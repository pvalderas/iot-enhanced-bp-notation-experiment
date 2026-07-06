# Import the necessary libraries:
import seaborn as sns
import numpy as np
from sklearn import preprocessing
from scipy import stats
import matplotlib.pyplot as plt

color_marks=([7.5,10,10,3.75,7.5,8.75,10,7.5,10,8.75,8.75,10,5,10,8.75,10,7.5,8.75])
color_times=np.array([35,25,60,30,30,30,30,45,40,15,15,30,30,25,25,15,30,15])
color_workload=np.array([44.67,52,38.33,45.33,35.67,27.33,39,37,21,46.67,25,25.67,33.67,25.67,29.00,30.33,26.00,18.67])

color_mentaldemand=np.array([30,55,40,50,25,40,35,30,25,35,55,25,55,25,45,30,20,30])
color_physicaldemand=np.array([20,15,5,10,15,25,5,5,15,5,5,10,15,5,10,15,5,20])
color_temporaldemand=np.array([30,65,5,60,35,25,55,30,15,40,20,30,45,20,10,50,25,10])
color_performance=np.array([35,65,30,20,55,20,20,50,15,65,20,25,20,30,25,25,30,5])
color_effort=np.array([45,70,40,65,25,25,30,50,25,40,25,25,25,25,20,45,25,15])
color_frustration=np.array([65,25,50,35,15,15,70,35,15,35,15,20,40,20,20,20,55,5])


physical_marks=([6.25,10,8.75,6.25,6.25,8.75,7.5,6.25,8.75,7.5,8.75,10,2.5,8.75,6.25,8.75,5,7.5])
physical_times=np.array([20,60,60,45,40,20,45,60,60,30,60,15,30,20,60,20,60,30])
physical_workload=np.array([33, 63,45.33, 36, 41.67, 57.67, 50, 34.33, 38.33, 53.33, 49.33, 49.33, 55.67, 34.67, 46.33, 31.33, 50.33, 61.33])

physical_mentaldemand=np.array([20,70,60,30,60,65,80,65,25,60,25,20,60,70,65,20,30,70])
physical_physicaldemand=np.array([5,10,15,5,10,25,20,15,20,25,30,15,15,5,20,20,15,5])
physical_temporaldemand=np.array([30,45,30,35,30,60,30,15,40,35,50,35,65,15,40,30,50,70])
physical_performance=np.array([40,75,25,35,55,40,50,15,40,75,80,40,25,25,50,35,30,50])
physical_effort=np.array([50,65,25,45,15,35,60,25,35,20,30,70,65,20,70,45,80,40])
physical_frustration=np.array([30,35,55,45,15,75,50,70,50,70,30,65,30,20,30,25,35,60])


alpha = 0.05

# Perform the t-test:
t_stat0, p_value_marks = stats.ttest_ind(color_marks, physical_marks)
t_stat1, p_value_time = stats.ttest_ind(color_times, physical_times)
t_stat2, p_value_workload = stats.ttest_ind(color_workload, physical_workload)

t_stat3, p_value_mentaldemand = stats.ttest_ind(color_mentaldemand, physical_mentaldemand)
t_stat4, p_value_physicaldemand = stats.ttest_ind(color_physicaldemand, physical_physicaldemand)
t_stat5, p_value_temporaldemand = stats.ttest_ind(color_temporaldemand, physical_temporaldemand)
t_stat6, p_value_performance = stats.ttest_ind(color_performance, physical_performance)
t_stat7, p_value_effort = stats.ttest_ind(color_effort, physical_effort)
t_stat8, p_value_frustration = stats.ttest_ind(color_frustration, physical_frustration)


# Interpret the results:
print("********************* T-TEST ***********************")
print("ASPECT - ALFA - SIGNIFICANT")
if p_value_marks < alpha:
	print("0. EFFECTIVENESS (MARKS) - "+str(round(p_value_marks,4))+ " - YES" )
else:
	print("0. Effectiveness (Marks):- "+str(round(p_value_marks,4))+ " - NO")

if p_value_time < alpha:
	print("1. EFFICIENCY (DEVELOPMENT TIME) - "+str(round(p_value_time,4))+ " - YES")
else:
	print("1. Efficiency (Development Time) - "+str(round(p_value_time,4))+ " - NO")

if p_value_workload < alpha:
	print("2. WORKLOAD - "+str(round(p_value_workload,4))+" - YES")
else:
	print("2. Workload - "+str(round(p_value_workload,4))+" - NO")

if p_value_mentaldemand < alpha:
	print("3. MENTAL DEMAND - "+str(round(p_value_mentaldemand,4))+ " - YES")
else:
	print("3. Mental Demand - "+str(round(p_value_mentaldemand,4))+ " - NO")

if p_value_physicaldemand < alpha:
	print("4. PHYSICAL DEMAND - "+str(round(p_value_physicaldemand,4))+ " - YES")
else:
	print("4. Physical Demand - "+str(round(p_value_physicaldemand,4))+ " - NO")

if p_value_temporaldemand < alpha:
	print("5. TEMPORAL DEMAND - "+str(round(p_value_temporaldemand,4))+ " - YES")
else:
	print("5. Temporal Demand - "+str(round(p_value_temporaldemand,4))+ " - NO")

if p_value_performance < alpha:
	print("6. PERFORMANCE - "+str(round(p_value_performance,4))+ " - YES")
else:
	print("6. Performance - "+str(round(p_value_performance,4))+ " - NO")

if p_value_effort < alpha:
	print("7. EFFORT - "+str(round(p_value_effort,4))+ " - YES")
else:
	print("7. Effort - "+str(round(p_value_effort,4))+ " - NO")

if p_value_frustration < alpha:
	print("8. FRUSTRATION - "+str(round(p_value_frustration,4))+ " - YES")
else:
	print("8. Frustration - "+str(round(p_value_frustration,4))+ " - NO")


# Interpret the Wilcoxon:
t_stat0, p_value_marks = stats.wilcoxon(color_marks, physical_marks)
t_stat1, p_value_time = stats.wilcoxon(color_times, physical_times)
t_stat2, p_value_workload = stats.wilcoxon(color_workload, physical_workload)

t_stat3, p_value_mentaldemand = stats.wilcoxon(color_mentaldemand, physical_mentaldemand)
t_stat4, p_value_physicaldemand = stats.wilcoxon(color_physicaldemand, physical_physicaldemand)
t_stat5, p_value_temporaldemand = stats.wilcoxon(color_temporaldemand, physical_temporaldemand)
t_stat6, p_value_performance = stats.wilcoxon(color_performance, physical_performance)
t_stat7, p_value_effort = stats.wilcoxon(color_effort, physical_effort)
t_stat8, p_value_frustration = stats.wilcoxon(color_frustration, physical_frustration)


# Interpret the results:
print("******************** WILCOXON **********************")
print("ASPECT - ALFA - SIGNIFICANT")
if p_value_marks < alpha:
	print("0. EFFECTIVENESS (MARKS) - "+str(round(p_value_marks,4))+ " - YES" )
else:
	print("0. Effectiveness (Marks):- "+str(round(p_value_marks,4))+ " - NO")
	
if p_value_time < alpha:
	print("1. EFFICIENCY (DEVELOPMENT TIME) - "+str(round(p_value_time,4))+ " - YES" )
else:
	print("1. Efficiency (Development Time):- "+str(round(p_value_time,4))+ " - NO")

if p_value_workload < alpha:
	print("2. WORKLOAD - "+str(round(p_value_workload,4))+" - YES")
else:
	print("2. Workload - "+str(round(p_value_workload,4))+" - NO")

if p_value_mentaldemand < alpha:
	print("3. MENTAL DEMAND - "+str(round(p_value_mentaldemand,4))+" - YES")
else:
	print("3. Mental Demand - "+str(round(p_value_mentaldemand,4))+" - NO")

if p_value_physicaldemand < alpha:
	print("4. PHYSICAL DEMAND - "+str(round(p_value_physicaldemand,4))+" - YES")
else:
	print("4. Physical Demand - "+str(round(p_value_physicaldemand,4))+" - NO")

if p_value_temporaldemand < alpha:
	print("5. TEMPORAL DEMAND - "+str(round(p_value_temporaldemand,4))+" - YES")
else:
	print("5. Temporal Demand - "+str(round(p_value_temporaldemand,4))+" - NO")

if p_value_performance < alpha:
	print("6. PERFORMANCE - "+str(round(p_value_performance,4))+" - YES")
else:
	print("6. Performance - "+str(round(p_value_performance,4))+" - NO")

if p_value_effort < alpha:
	print("7. EFFORT - "+str(round(p_value_effort,4))+" - YES")
else:
	print("7. Effort - "+str(round(p_value_effort,4))+" - NO")

if p_value_frustration < alpha:
	print("8. FRUSTRATION - "+str(round(p_value_frustration,4))+" - YES")
else:
	print("8. Frustration - "+str(round(p_value_frustration,4))+" - NO")




