import pandas

df = pandas.read_csv("nato_phonetic_alphabet.csv")

dict_df = { row.letter : row.code for (item, row) in df.iterrows()}

name = input("What's your name? ")

ans = [dict_df[letter.upper()] for letter in name]
print(ans)