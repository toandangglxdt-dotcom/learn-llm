



m_contact = [
    {"name": "Nam", "phone": "0901234567"},
    {"name": "Lan", "phone": "0987654321"}
]

def add_contact(contact, name, phone):
    new_contact = {"name": name, "phone": phone}
    for items in contact:
        if items["phone"] == new_contact["phone"]:
            print('Phone number already existed in contact list.')
            return False

    print(f'Added {phone} ({name}) into contact list.')
    contact.append(new_contact)
    return True



# add_contact(m_contact, name = "Hoa", phone = "0933333333")
# print(m_contact)

# add_contact(m_contact, name = "Hoa", phone = "0933333333")
# print(m_contact)

# print(len(m_contact))


def find_contact(contact, name):
    for items in contact:
        if items["name"] == name:
            return items

# print(find_contact(m_contact, "Lan"))
# print(find_contact(m_contact, "Minh"))
# print(find_contact(m_contact, "Lan")["phone"])


def delete_contact(contact, name):
    items = find_contact(contact = contact, name = name)
    if items is not None:
        print(f'Removed {items["phone"]} ({items["name"]}).')
        contact.remove(items)
        return True

    print(f'There is no one contact {name}.')
    return False

# print(delete_contact(m_contact, "Lan"))
# print(m_contact)

menu = '''
    MENU
        1. Add new contact
        2. Find contact
        3. Delete contact
        4. Leave
'''


while True:     
    print(menu)
    try:
        inp = int(input('Input number: '))
    except ValueError:
        print('Please input number from menu to continue.')
        continue

    if inp == 4:
        break
    elif inp == 1:
        name = input('Input Name: ')
        phone = input('Input Phone: ')
        add_contact(contact = m_contact, name = name, phone = phone)
    elif inp == 2:
        name = input('Input Name: ')
        rs = find_contact(contact = m_contact, name = name)
        if rs is None:
            print(f'There is no one name {name} in contact list')
        else:
            print(rs)
    elif inp == 3:
        name = input('Input Name: ')
        delete_contact(contact = m_contact, name = name)
    else:
        print('Please choose a number from 1 to 4.')