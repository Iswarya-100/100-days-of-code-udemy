import pandas as pd

data = pd.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data_20260606.csv")

gray_ones = data[data["Primary Fur Color"] == "Gray"]
gray_cnt = gray_ones["Primary Fur Color"].count()

cinnamon_ones = data[data["Primary Fur Color"] == "Cinnamon"]
cinnamon_cnt = cinnamon_ones["Primary Fur Color"].count()

black_ones = data[data["Primary Fur Color"] == "Black"]
black_cnt = black_ones["Primary Fur Color"].count()

data_dict = {
    "Fur Color" : ["gray", "red", "black"],
    "Count" : [gray_cnt, cinnamon_cnt, black_cnt]
}

data_df = pd.DataFrame(data_dict)
data_df.to_csv("squirrel.csv")