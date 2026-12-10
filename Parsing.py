import pandas as pd

df = pd.read_excel("telemetry_data.xlsx") # This loads the CSV file in enabling pandas to read it
groupedTurbinesbyTemp = df.groupby("turbine_id")["temperature_c"].mean() # This groups the turbines by turbine ID and only selects the temperature columns calculating the mean temperature for each turbine ID
groupedTurbinesbyVibration = df.groupby("turbine_id")["vibration_mm_s"].max() # This groups the turbines by turbine ID and only selects the vibration columns calculating the maximum vibration level for each turbine ID

failedTurbines = (groupedTurbinesbyTemp > 85) | (groupedTurbinesbyVibration > 15.0) # This performs the anomaly check, checking for each turbine whether their mean temperature exceeds 85 or their maximum vibration level exceeds 15

failedIDs = failedTurbines[failedTurbines].index # This goes through the Series and creates a new Series storing the turbine IDs which only had 'True' in the anomaly check

print("Failed Turbines are: ")

for turbine_id in failedIDs: # This goes through every turbine id in the Series and printing their ID
    print(turbine_id)  
