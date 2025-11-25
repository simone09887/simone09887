from datetime import datetime, date

print("Hi, welcome to the rollercoaster! 🎢 In order to seat, you must answer a few questions:")
bill = 0
def user_birthdate():
    prompt = "please write down your birthday date, (gg/mm/aaaa o aaaa-mm-gg): "
    formats = ["%d/%m/%Y", "%Y-%m-%d"]

    while True:
        s = input(prompt).strip()
        for fmt in formats:
            try:
                dt = datetime.strptime(s, fmt).date()
                return dt
            except ValueError:
                continue
        else:
            print("Invalid format. Usa gg/mm/aaaa o aaaa-mm-gg.")

def calculate_age(birth_date):
    today = date.today()
    age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    return age

# ottieni la data di nascita
birth_date = user_birthdate()

# calcola l'età
age = calculate_age(birth_date)
print(f"Hai {age} anni. 🎉")
if age <= 12:
    bill = 5
    print("you must pay 5$")
elif age <= 18:
    bill = 7
    print("you must pay 7$")

else:
    bill = 10
    print("you must pay 10$")


# chiedi altezza
def get_height():
    while True:
        h = input("Please enter your height in centimeters: ")
        if "." in h or "," in h:
            print("Invalid format. Please enter only a whole number without commas or dots.")
            continue

        try:
            return int(h)
        except ValueError:
            print("Invalid format. Please enter only a numeric value.")

height = get_height()
if height >= 120:
   print("Welcome on the rollercoaster 🎢, please take your seat!")
   photo = input("Do you want to add a photo? (yes or no): ")
   if photo.lower() == "yes":
        print(f"the total cost of the rollercoaster plus the pic is: {bill + 5}$")
   elif photo.lower() == "no":
        print(f"the total cost of the rollercoaster is: {bill}$")
   #bill += 3
else:
    print("Sorry, for your safety, you must be at least 120 centimeters tall for getting access to this ride 😿")
