# IMPORTS
from tests_suites import con_test, pro_test, upd_test, img_test, str_test

# FANCY CLI INTERFACE
print("\n" + "=" * 42)
print("       IKODECK FIRMWARE TESTER")
print("=" * 42)
print("Elérhető tesztek:")
print("  CON-001 - CON-008  | Connection")
print("  PRO-001 - PRO-015  | Protocol")
print("  UPD-001 - UPD-006  | Update")
print("  IMG-001 - IMG-010  | Image")
print("  STR-001 - STR-003  | Stress")

response = input("\nTesztazonosító (például CON-001): ").strip().upper()

# DICTIONARY WITH EVERY FUNCTION
tests = {
    "CON-001": con_test.con001,
    "CON-002": con_test.con002,
    "CON-003": con_test.con003,
    "CON-004": con_test.con004,
    "CON-005": con_test.con005,
    "CON-006": con_test.con006,
    "CON-007": con_test.con007,
    "CON-008": con_test.con008,
    
    "PRO-001": pro_test.pro001,
    "PRO-002": pro_test.pro002,
    "PRO-003": pro_test.pro003,
    "PRO-004": pro_test.pro004,
    "PRO-005": pro_test.pro005,
    "PRO-006": pro_test.pro006,
    "PRO-007": pro_test.pro007,
    "PRO-008": pro_test.pro008,
    "PRO-009": pro_test.pro009,
    "PRO-010": pro_test.pro010,
    "PRO-011": pro_test.pro011,
    "PRO-012": pro_test.pro012,
    "PRO-013": pro_test.pro013,
    "PRO-014": pro_test.pro014,
    "PRO-015": pro_test.pro015,

    "UPD-001": upd_test.upd001,
    "UPD-002": upd_test.upd002,
    "UPD-003": upd_test.upd003,
    "UPD-004": upd_test.upd004,
    "UPD-005": upd_test.upd005,
    "UPD-006": upd_test.upd006,

    "IMG-001": img_test.img001,
    "IMG-002": img_test.img002,
    "IMG-003": img_test.img003,
    "IMG-004": img_test.img004,
    "IMG-005": img_test.img005,
    "IMG-006": img_test.img006,
    "IMG-007": img_test.img007,
    "IMG-008": img_test.img008,
    "IMG-009": img_test.img009,
    "IMG-010": img_test.img010,

    "STR-001": str_test.str001,
    "STR-002": str_test.str002,
    "STR-003": str_test.str003
}

# FANCY CLI INTERFACE STUFF
test = tests.get(response)
if test is None:
    print(f"\nIsmeretlen tesztazonosító: {response}")
else:
    print("\n" + "-" * 42)
    print(f"Teszt futtatása: {response}")
    print("-" * 42)

    try:
        passed = test()
    except Exception as error:
        print(f"Eredmény: FUTÁSI HIBA — {error}")
    else:
        if passed:
            print("Eredmény: SIKERES")
        else:
            print("Eredmény: SIKERTELEN")

    print("-" * 42)