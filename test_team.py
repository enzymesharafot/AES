import unittest
from Key_GeneRation.main import run_member1
from Encryption.main import run_member2
from Deceryption.main import run_member3
from Encryption.prepare_round_keys import prepare_round_keys
from Encryption.round_keys_data import ROUND_KEYS
from shared_contract import bytes_to_state, state_to_bytes
from team_main import run_team

class TestAES(unittest.TestCase):
    def test_member1_key_schedule_lecture(self):
        state, keys = run_member1("secretmessagenow", "satishcjisboring")
        self.assertEqual(len(keys), 11)
        self.assertEqual(keys[1], [
            [0x8B, 0xF8, 0x91, 0xE3], [0xFE, 0x96, 0xE5, 0x8C],
            [0xF1, 0x92, 0xF0, 0x9E], [0x29, 0x43, 0x2C, 0x4B],
        ])
        self.assertEqual(state_to_bytes(state), b"secretmessagenow")

    def test_member2_standard_cipher(self):
        state = bytes_to_state(bytes.fromhex("00112233445566778899AABBCCDDEEFF"))
        keys = prepare_round_keys(ROUND_KEYS)
        actual = state_to_bytes(run_member2(state, keys)).hex().upper()
        self.assertEqual(actual, "69C4E0D86A7B0430D8CDB78070B4C55A")

    def test_member3_standard_decipher(self):
        state = bytes_to_state(bytes.fromhex("69C4E0D86A7B0430D8CDB78070B4C55A"))
        keys = prepare_round_keys(ROUND_KEYS)
        self.assertEqual(state_to_bytes(run_member3(state, keys)).hex().upper(),
                         "00112233445566778899AABBCCDDEEFF")

    def test_team_lecture_example(self):
        ciphertext, plaintext = run_team("secretmessagenow", "satishcjisboring")
        self.assertEqual(ciphertext.hex().upper(), "6441FAFDDCF9427BA266E9AFED3137CE")
        self.assertEqual(plaintext, b"secretmessagenow")

    def test_team_other_ascii(self):
        ct, pt = run_team("ABCDEFGHIJKLMNOP", "abcdefghijklmnop")
        self.assertEqual(pt, b"ABCDEFGHIJKLMNOP")
        self.assertEqual(len(ct), 16)

    def test_team_utf8_16_bytes(self):
        plaintext = "অঅঅঅঅ!" # five 3-byte Bangla characters + one ASCII byte
        ct, pt = run_team(plaintext, "satishcjisboring")
        self.assertEqual(pt.decode("utf-8"), plaintext)
        self.assertEqual(len(ct), 16)

    def test_invalid_length(self):
        with self.assertRaises(ValueError):
            run_team("too short", "satishcjisboring")
        with self.assertRaises(ValueError):
            run_team("secretmessagenow", "short")

    def test_contract_does_not_mutate_inputs(self):
        state, keys = run_member1("secretmessagenow", "satishcjisboring")
        state_copy = [row[:] for row in state]
        keys_copy = [[row[:] for row in key] for key in keys]
        ciphertext = run_member2(state, keys)
        self.assertEqual(state, state_copy)
        plaintext = run_member3(ciphertext, keys)
        self.assertEqual(plaintext, state_copy)
        self.assertEqual(keys, keys_copy)

if __name__ == "__main__":
    unittest.main()
