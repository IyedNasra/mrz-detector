#!/usr/bin/env python3
import json

def parse(mrz: list):
    if len(mrz) != 2 or mrz[0][0] != "P":
        return {"error": "Only input passport images/Image not clear"}

    # Tolerating OCR mistakes
    for i in range(len(mrz)):
        while len(mrz[i]) < 44:
            mrz[i] = mrz[i] + "<"

    passport_type = mrz[0][0]
    passport_subtype = mrz[0][1] if mrz[0][1] != '<' else None
    issuing_country = mrz[0][2:5]

    # Splitting name and surname
    name_surname = mrz[0][5:].split('<<')
    surname = name_surname[0].replace('<', ' ').strip()
    name = name_surname[1].replace('<', ' ').strip()

    passport_number = mrz[1][0:9]
    check_digit1 = mrz[1][9]
    nationality = mrz[1][10:13]
    birth_date = mrz[1][13:19]
    check_digit2 = mrz[1][19]
    gender = mrz[1][20] if mrz[1][20] != '<' else 'unspecified'
    expiration_date = mrz[1][21:27]
    check_digit3 = mrz[1][27]

    personal_number = mrz[1][28:42].replace('<', '')
    check_digit4 = mrz[1][42]
    check_digit5 = mrz[1][43]

    details = {
        "passport": {
            "type": passport_type,
            "subtype": passport_subtype,
            "issuing_country": issuing_country,
            "number": passport_number,
            "nationality": nationality,
            "expiration_date": expiration_date
        },
        "person": {
            "name": name,
            "surname": surname,
            "birth_date": birth_date,
            "gender": gender,
            "personal_number": personal_number
        },
        "check_digits": {
            "passport_number": check_digit1,
            "birth_date": check_digit2,
            "expiration_date": check_digit3,
            "personal_number": check_digit4,
            "final_check": check_digit5
        }
    }

    return details
