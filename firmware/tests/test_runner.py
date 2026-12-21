from connection import test_handshake
from connection import test_connection

response = input("WELCOME TO IKODECK FIRMWARE TESTER\n" \
"What test would you like to run?\n" \
"\t- TEST HANDSHAKE (CON-001 - CON-008)\n" \
"\t- TEST CONNECTION (PRO-001 - PRO-008)\n" \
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
    "CON-001": test_handshake.con001,
    "CON-002": test_handshake.con002,
    "CON-003": test_handshake.con003,
    "CON-004": test_handshake.con004,
    "CON-005": test_handshake.con005,
    "CON-006": test_handshake.con006,
    "CON-007": test_handshake.con007,
    "CON-008": test_handshake.con008,
    
    "PRO-001": test_connection.pro001,
    "PRO-002": test_connection.pro002,
    "PRO-003": test_connection.pro003,
    "PRO-004": test_connection.pro004,
    "PRO-005": test_connection.pro005,
    "PRO-006": test_connection.pro006,
    "PRO-007": test_connection.pro007,
    "PRO-008": test_connection.pro008
}

test = tests.get(response)
if test is not None:
    test()