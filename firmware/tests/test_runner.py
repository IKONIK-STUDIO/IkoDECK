from connection import test_handshake

response = input("WELCOME TO IKODECK FIRMWARE TESTER\n" \
"What test would you like to run?\n" \
"\t- TEST HANDSHAKE (CON-001 - CON-008)\n" \
"\t- TEST CONNECTION ()\n" \
"\t- TEST PROTOCOL ERRORS ()\n" \
"\t- TEST RECOVERY ()\n" \
"\t- TEST IMAGE DATA ()\n" \
"\t- TEST IMAGE SIZE ()\n" \
"\t- TEST IMAGE TIMEOUT ()\n" \
"\t- TEST IMAGE TRANSFER ()\n" \
"\t- TEST COMMANDS ()\n" \
"\t- TEST INVALID MESSAGES ()\n" \
"\t- TEST MESSAGE FORMAT ()\n" \
"\t- TEST LARGE MESSAGE ()\n" \
"\t- TEST REPEATED TRANSFERS ()\n" \
"\t- TEST UPDATE COMPLETION ()\n" \
"\t- TEST UPDATE SESSION ()\n")

tests = {
    "TEST HANDSHAKE CON-001": test_handshake.con001,
    "TEST HANDSHAKE CON-002": test_handshake.con002,
    "TEST HANDSHAKE CON-003": test_handshake.con003,
    "TEST HANDSHAKE CON-004": test_handshake.con004,
    "TEST HANDSHAKE CON-005": test_handshake.con005,
    "TEST HANDSHAKE CON-006": test_handshake.con006,
    "TEST HANDSHAKE CON-007": test_handshake.con007,
    "TEST HANDSHAKE CON-008": test_handshake.con008,
}

test = tests.get(response)
if test is not None:
    test()