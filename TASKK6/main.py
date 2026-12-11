def clean_name(name):
    name = " ".join(name.strip().split())
    return name.title()
print(clean_name("  aHMED   ali "))
print(clean_name("sARA  hassan"))
print(clean_name("  omAR mohamed "))
print(clean_name("MARIAM   adel"))
print(clean_name("nOUR  ibrahim"))
print(clean_name("youssef  samir"))
print(clean_name("hana  kamal"))
print(clean_name("kARIM  said"))
print(clean_name("salma  amin"))
def clean_phone(phone):
    phone = phone.strip()

    if phone.startswith("+20"):
        phone = "0" + phone[3:]

    phone = phone.replace(" ", "")
    phone = phone.replace("-", "")
    phone = phone.replace("(", "")
    phone = phone.replace(")", "")

    return phone

def clean_email(email):
    return email.strip().lower()

def validate_phone(phone):
    errors = []

    if len(phone) != 11:
        errors.append("Invalid phone number length")

    if not phone.isdigit():
        errors.append("Phone number contains non-digit characters")

    if not phone.startswith(("010", "011", "012", "015")):
        errors.append("Invalid phone number prefix")

    return errors

def validate_email(email):
    errors = []

    if email.count("@") != 1:
        errors.append("Invalid email address")

    else:
        username, domain = email.split("@")

        if not username or not domain or "." not in domain:
            errors.append("Invalid email address")

    if not email.endswith((".com", ".eg")):
        errors.append("Invalid email extension")

    return errors

def process_contacts():

    total = 0
    valid_count = 0
    rejected_count = 0

    with open("contacts_raw.txt", "r", encoding="utf-8") as file, \
         open("contacts_clean.txt", "w", encoding="utf-8") as clean_file, \
         open("rejected.txt", "w", encoding="utf-8") as rejected_file:

        for line in file:

            if not line.strip():
                continue

            total += 1

            parts = line.strip().split(";")

            if len(parts) != 3:
                rejected_file.write(
                    f"{line.strip()};Reason: Invalid record format\n"
                )
                rejected_count += 1
                continue

            name = parts[0]
            phone = parts[1]
            email = parts[2]
            name = clean_name(name)
            phone = clean_phone(phone)
            email = clean_email(email)
            errors = validate_phone(phone)
            errors.extend(validate_email(email))
            if len(errors) == 0:

                clean_file.write(
                    f"{name};{phone};{email}\n"
                )

                valid_count += 1

            else:

                reasons = " | ".join(errors)

                rejected_file.write(
                    f"{name};{phone};{email};Reason: {reasons}\n"
                )

                rejected_count += 1
    print("========== Contacts Report ==========")
    print(f"Total: {total}")
    print(f"Valid: {valid_count}")
    print(f"Rejected: {rejected_count}")
    print("=====================================")
process_contacts()

