# AI & ML class B Assignment

#Number6
#Create a set of all students in your class (atleast 10 names)
All_students = {"Musa", "Zara", "Kim", "Fidelis", "Usman", "Ogechi", "Doris", "Adeola", "Femi", "Uchechukwu", "Amina"}
#Monday attendances
Monday = {"Musa","Zara","Usman","Fidelis"}
#Tuesday attendances
Tuesday = {"Kim","Ogachi","Doris","Fidelis"}
#Wednesday attendances
Wednesday = {"Femi","Zara","Amina","Usman"}
#Set operations for 3 days
All_3_days = Monday & Tuesday & Wednesday
missed_at_least_one_day = All_students - All_3_days
only_once = set()
for students in All_students:
    count = 0
    if students in Monday:
     count += 1
    if students in Tuesday:
     count += 1
    if students in Wednesday:
     count += 1
    if count == 1:
     only_once.add(students)
never_attended = All_students - (Monday|Tuesday|Wednesday)
print ("who attended all 3 days:", All_3_days)
print ("who missed at least one day",missed_at_least_one_day)
print ("who only came once:", only_once)
print ("who never attended:", never_attended)


#Number 8

full_name = "Collins Uchechukwu Iroleh"
mother_name = "Helen Iroleh"
street = "Rock Heaven"

combined = (full_name + mother_name + street).replace(" ", "").lower()
char_count = len(combined)
unique_letters = set(combined)

vowels = set("aeiou")
vowel_count = sum(1 for ch in combined if ch in vowels)
vowel_percentage = (vowel_count / char_count) * 100

# Most repeated letter
from collections import Counter
if combined:
    most_common = Counter(combined).most_common(1)[0][0]
else:
    most_common = None

has_all_vowels = vowels.issubset(unique_letters)

print(f"Total characters (no spaces): {char_count}")
print(f"Unique letters: {unique_letters}")
print(f"Vowel percentage: {vowel_percentage:.1f}%")
print(f"Most repeated letter: {most_common}")
print(f"Contains all 5 vowels: {has_all_vowels}")


#number 1
# Your Name, Your Cipher
# Full name stored in a variable
full_name = "Collins Uchechukwu Iroleh"

# Shift number = number of characters in first name "Collins" = 7
shift = len("Collins")

# Encrypt function
def encrypt(name, shift):
    encrypted = ""
    for char in name:
        if char.isalpha():
            if char.isupper():
                encrypted += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                encrypted += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        else:
            encrypted += char
    return encrypted

# Decrypt function
def decrypt(name, shift):
    decrypted = ""
    for char in name:
        if char.isalpha():
            if char.isupper():
                decrypted += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            else:
                decrypted += chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
        else:
            decrypted += char
    return decrypted

# Run it
encrypted_name = encrypt(full_name, shift)
decrypted_name = decrypt(encrypted_name, shift)

print("Original name  :", full_name)
print("Shift number   :", shift)
print("Encrypted name :", encrypted_name)
print("Decrypted name :", decrypted_name)


#Number3
Buildings = [
    ("Government House", "Government", 1927),
    ("Jos Plaza", "Shopping Plaza", 2008),
    ("Jossy Royal Hotel", "Hotel", 1962),
    ("University of Jos Senate Building", "School", 1975),
    ("Rayfield Plaza", "Shopping Plaza", 2019),
    ("Cruise yard", "Hotel", 1995),
    ("Plateau State Secretariat", "Government", 1983),
    ("Hill Crest High School", "School", 2003)
]
year_of_building = []

for i in range(len(Buildings)):
    year_of_building.append(Buildings[i][2])

#oldest year
print(year_of_building)
oldest_year = min(year_of_building)        
print(f"The oldest year has its year as {oldest_year}")
for i in range(len(Buildings)):
    if Buildings[i][2] == oldest_year:
        print(f"The building with the oldest year as {oldest_year} is {Buildings[i][0]}")

#average year
sum_of_years = sum(year_of_building)
print(f"The average age of buildings is {sum_of_years // len(Buildings)}")

#unique buildings
unique_buildings = set()
for i in range(len(Buildings)):
    unique_buildings.add(Buildings[i][1])
print("The unique buildings are: \n")
print(unique_buildings)

#buildings_after_2000
for i in range(len(Buildings)):
    if Buildings[i][2] > 2000:
        print(f"The building, {Buildings[i][0]} was built after 2000")






#Number2
#Birthday countdown Machine (Using Variable, Tuples, Arithmetic)
# Step 1: Get inputs
today_day = int(input("Enter today's day: "))
today_month = input("Enter today's month: ")
today_year = int(input("Enter today's year: "))

My_birthday_day = int(input("Enter your birthday day: "))
My_birthday_month = input("Enter your birthday month: ")
My_birthday_year = int(input("Enter your birthday year: "))

# Step 2: Normalize the month string so "january", "JANUARY", " January " all match "January"
My_birthday_month = My_birthday_month.strip().capitalize()

q = My_birthday_day

# Step 3: Month codes for Zeller's congruence (Jan/Feb treated as months of previous year)
month_list = [("January", 13), ("February", 14),
              ("March", 3), ("April", 4),
              ("May", 5), ("June", 6),
              ("July", 7), ("August", 8),
              ("September", 9), ("October", 10),
              ("November", 11), ("December", 12)]

# Step 4: If born in Jan or Feb, treat as previous year for the formula
if My_birthday_month == "January" or My_birthday_month == "February":
    My_birthday_year -= 1

# Step 5: Find the month code 'm'
m = None
for name, August in month_list:
    if My_birthday_month == name:
        m = 8

if m is None:
    print("Invalid month entered. Please check spelling and try again.")
else:
    # Step 6: Apply Zeller's congruence formula
    K = My_birthday_year % 100          # year of the century
    J = My_birthday_year // 100         # zero-based century

    h = (q + (13 * (m + 1) // 5) + K + (K // 4) + (J // 4) + 5 * J) % 7

    # Step 7: Map h to a weekday name
    result = [
        (0, "Saturday"), (1, "Sunday"),
        (2, "Monday"), (3, "Tuesday"),
        (4, "Wednesday"), (5, "Thursday"),     
        (6, "Friday")
    ]

    print(f"The day of the week of which you were born is {result[h][1]}")



