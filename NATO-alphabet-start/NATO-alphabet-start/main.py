#TODO 1. Create a dictionary in this format:
import pandas as pd

# data = pd.read_csv(r"C:\Users\lenovo\OneDrive - HOTELERA YALKUITO SA DE CV\Desktop\No Borrar Daniel\32 Web Development\02 Python\26_Day_26_List_Comprehension\NATO-alphabet-start\NATO-alphabet-start\nato_phonetic_alphabet.csv")
# data_dict = {row.letter: row.code for index, row in data.iterrows()}

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.
# word = input("Enter a word: ").upper()
# output_list = [data_dict[letter] for letter in word]
# print(output_list)

data = pd.read_csv(r"C:\Users\lenovo\OneDrive - HOTELERA YALKUITO SA DE CV\Desktop\No Borrar Daniel\32 Web Development\02 Python\26_Day_26_List_Comprehension\NATO-alphabet-start\NATO-alphabet-start\nato_phonetic_alphabet.csv")
data_dict = {row.letter: row.code for index, row in data.iterrows()}

word = input("enter name: ").upper()
result = [data_dict[code] for code in word]
print(result)