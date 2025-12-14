bday_dict = {"bob": "01/02/03", "frank": "03/02/01", "jeff" : "03/03/03", "joe": "02/02/02", "ted": "01/01/01"}
print("Welcome to the birthday dictionary. We know the birthdays of:")
for name in bday_dict:
    print(name)
des_name = input("Whose birthday do you want to look up?\n")
des_name = des_name.lower()
print(des_name + "'s birthday is " + bday_dict[des_name])
