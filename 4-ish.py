email = input('Email kiriting: ')

if "@" in email and (email.endswith('.com') or email.endswith('.uz')) and email == email.strip():
    print("Email togri")
else:
    print("Email notogri")