# Name: [K Kannan]
# Roll Number: [Your Roll Number]
# Assignment: Python Loops & Automation - Subjective Question

print("===== Task 1: Find Maximum and Minimum =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
temperatures = [28, 32, 27, 29, 31, 35, 30] #[28, 32, 35, 29, 31, 27, 30]
check_tempMin = 0
check_tempMax = 0
for innertemp in range(len(temperatures)):
    if(temperatures[innertemp] > check_tempMax):
      check_tempMax = temperatures[innertemp]
    if(temperatures[innertemp] < check_tempMin):
      check_tempMin = temperatures[innertemp]
    if(check_tempMin == 0):
      check_tempMin = temperatures[innertemp]
print("Highest Temperature:", check_tempMax, "°C")
print("Lowest Temperature:", check_tempMin, "°C")


print("\n===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
temperatures = [28, 32, 35, 29, 31, 27, 30]
count_maxtemprature = 0
valid_temp = 30
for temp in temperatures:
  check_temp = temp
  if(check_temp > valid_temp):
    count_maxtemprature = count_maxtemprature + 1
  else:
    continue
print("Hot Days > 30°C :", count_maxtemprature);


print("\n===== Task 3: Alert System =====")
temperatures = [28, 32, 35, 40, 31, 33, 30]
temperatures = [28, 32, 35, 40, 31, 33, 30]
count_hotdaysAlert = 0
count_exteremtemprature = 0
maxtemprature = 30
for temp in temperatures:
  count_exteremtemprature = count_exteremtemprature + 1
  valid_temprature = temp
  if(valid_temprature >= 40):
    break
  if(valid_temprature > maxtemprature):
    count_hotdaysAlert = count_hotdaysAlert + 1
print("Hot Days before alert:",count_hotdaysAlert)
print("Alert! Extreme temperature 40°C detected on Day :",count_exteremtemprature)
