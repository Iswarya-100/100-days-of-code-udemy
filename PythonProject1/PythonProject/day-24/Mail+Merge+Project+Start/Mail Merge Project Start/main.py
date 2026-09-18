#TODO: Create a letter using starting_letter.txt
with open("./Input/Names/invited_names.txt") as file:
    names = file.readlines()



with open("./Input/Letters/starting_letter.txt") as letter:
    text = letter.read()


for name in names:
    name = name.strip()
    end_letter = text.replace("[name]", name)
    file_name = f"letter_to_{name}.txt"
    with open(f"./Output/ReadyToSend/{file_name}", "w") as file:
        file.write(end_letter)
