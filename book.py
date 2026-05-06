import csv
import re
from pprint import pprint


with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)


for contact in contacts_list[1:]:
    fio_parts = []
    for i in range(3):
        if contact[i]:
            fio_parts.extend(contact[i].split())

    contact[0] = fio_parts[0] if len(fio_parts) > 0 else ''
    contact[1] = fio_parts[1] if len(fio_parts) > 1 else ''
    contact[2] = fio_parts[2] if len(fio_parts) > 2 else ''


for contact in contacts_list[1:]:
    if not contact[5]:  # Если поле пустое, пропускаем
        continue


    extension = ''

    ext_match = re.search(r'(?:доб\.?|extension|ext\.?)[\s$]*(\d+)', contact[5], re.IGNORECASE)
    if ext_match:
        extension = ext_match.group(1)

        contact[5] = re.sub(r'(?:доб\.?|extension|ext\.?)[\s$]*\d+', '', contact[5], flags=re.IGNORECASE)


    digits = re.sub(r'\D', '', contact[5])


    if len(digits) == 10:
                formatted_phone = f"+7({digits[:3]}){digits[3:6]}-{digits[6:8]}-{digits[8:]}"
    elif len(digits) == 11 and digits.startswith('7'):

        formatted_phone = f"+7({digits[1:4]}){digits[4:7]}-{digits[7:9]}-{digits[9:]}"
    elif len(digits) == 11 and digits.startswith('8'):

        formatted_phone = f"+7({digits[1:4]}){digits[4:7]}-{digits[7:9]}-{digits[9:]}"
    else:

        formatted_phone = contact[5]


    contact[5] = f"{formatted_phone} доб.{extension}" if extension else formatted_phone


contacts_dict = {}
for contact in contacts_list[1:]:
    key = (contact[0], contact[1])

    if key not in contacts_dict:
        contacts_dict[key] = contact.copy()
    else:
        existing = contacts_dict[key]
        for i in range(len(contact)):
            if existing[i] == '' and contact[i] != '':
                existing[i] = contact[i]


normalized_contacts = [contacts_list[0]] + list(contacts_dict.values())


with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(normalized_contacts)