#MINI PROJECT
#Create data structure
contacts = [
    {"name": "James Omondi",  "phone": "0712345678", "skill": "welding",      "city": "Nairobi"},
    {"name": "Sandra Weru",   "phone": "0723456789", "skill": "tiling",       "city": "Mombasa"},
    {"name": "Patrick Njiru", "phone": "0734567890", "skill": "phone repair", "city": "Nairobi"},
    {"name": "Grace Achieng", "phone": "0745678901", "skill": "copywriting",  "city": "Kisumu"},
    {"name": "Brian Kamau",   "phone": "0756789012", "skill": "upholstery",   "city": "Nairobi"},
]

print("Contacts stored:", len(contacts))
print(contacts[0])

#Display all contacts
contacts = [
    {"name": "James Omondi",  "phone": "0712345678", "skill": "welding",      "city": "Nairobi"},
    {"name": "Sandra Weru",   "phone": "0723456789", "skill": "tiling",       "city": "Mombasa"},
    {"name": "Patrick Njiru", "phone": "0734567890", "skill": "phone repair", "city": "Nairobi"},
    {"name": "Grace Achieng", "phone": "0745678901", "skill": "copywriting",  "city": "Kisumu"},
    {"name": "Brian Kamau",   "phone": "0756789012", "skill": "upholstery",   "city": "Nairobi"},
]


print("===== CONTACT BOOK =====")
for i, contact in enumerate(contacts):
    print(f"\n{i+1}. {contact['name']}")
    print(f"   Phone : {contact['phone']}")
    print(f"   Skill : {contact['skill']}")
    print(f"   City  : {contact['city']}")

#Note on enumerate(): enumerate() gives you both the index and the item as you loop. i is the index number,
#contact is the dictionary. It starts at 0, so i+1 gives you numbering that starts at 1.

#Step 3
contacts = [
    {"name": "James Omondi",  "phone": "0712345678", "skill": "welding",      "city": "Nairobi"},
    {"name": "Sandra Weru",   "phone": "0723456789", "skill": "tiling",       "city": "Mombasa"},
    {"name": "Patrick Njiru", "phone": "0734567890", "skill": "phone repair", "city": "Nairobi"},
    {"name": "Robert Kyalo", "phone": "0745678901", "skill": "copywriting",  "city": "Kisumu"},
    {"name": "Brian Kamau",   "phone": "0756789012", "skill": "upholstery",   "city": "Nairobi"},
]

search_name = "Robert Kyalo"
found = False

for contact in contacts:
    if contact["name"] == search_name:
        print("Contact found:")
        print(f"  Name  : {contact['name']}")
        print(f"  Phone : {contact['phone']}")
        print(f"  Skill : {contact['skill']}")
        print(f"  City  : {contact['city']}")
        found = True
        break

if not found:
    print("No contact found with name:", search_name)

#Search by city
contacts = [ 
    {"name": "James Otieno",  "phone": "0712345678", "skill": "welding",      "city": "Nairobi"},
    {"name": "Estefeny Onsembe",   "phone": "0723456789", "skill": "tiling",       "city": "Mombasa"},
    {"name": "John Mukasa", "phone": "0734567890", "skill": "phone repair", "city": "Nairobi"},
    {"name": "Robert Kyalo", "phone": "0745678901", "skill": "copywriting",  "city": "Kisumu"},
    {"name": "Kingsley Kyalo",   "phone": "0756789012", "skill": "upholstery",   "city": "Nairobi"},
]

search_city = "Nairobi"
print(f"Contacts in {search_city}:")

for contact in contacts:
    if contact["city"] == search_city:
        print(f"  {contact['name']} | {contact['skill']} | {contact['phone']}")

#Adding a New Contract
contacts = [
    {"name": "James Omondi",  "phone": "0712345678", "skill": "welding",   "city": "Nairobi"},
    {"name": "Sandra Weru",   "phone": "0723456789", "skill": "tiling",    "city": "Mombasa"},
]

print("Before:", len(contacts), "contacts")

# Add a new contact
new_contact = [
    {"name": "Gianna Ndanu", "phone": "0798765432", "skill": "beekeeping", "city": "Nakuru"}
]

contacts.append(new_contact)
print("After:", len(contacts), "contacts")
print("Last contact:", contacts[-1])

