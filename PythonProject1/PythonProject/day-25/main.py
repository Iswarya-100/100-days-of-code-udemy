# with open("weather_data.csv", "r") as file:
#     data = file.readlines()
#
# print(data)
#


# import csv
#
# with open("weather_data.csv") as file:
#     data = csv.reader(file)
#
#     temperatures = []
#     for row in data:
#         if row[1] != "temp":
#             temperatures.append(int(row[1]))
#
# print(temperatures)

import pandas

data = pandas.read_csv("weather_data.csv")

# print(f"Maximum Temperature : {data["temp"].max()}")

# print(data[data.temp == data.temp.max()])
monday = data[data.day == "Monday"]
print(monday.condition)
