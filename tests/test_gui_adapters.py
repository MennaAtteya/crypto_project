import pytest

from gui.algorithm_adapters import ALGORITHMS, run_algorithm


@pytest.mark.parametrize(
    ("name", "text", "keys", "ciphertext", "expected_plaintext"),
    [
        ("Caesar Cipher", "HELLO", {"shift": "3"}, "KHOOR", "HELLO"),
        ("Multiplicative Cipher", "HELLO", {"multiplier": "3"}, "VMHHQ", "HELLO"),
        ("Affine Cipher", "AFFINECIPHER", {"a": "5", "b": "8"}, "IHHWVCSWFRCP", "AFFINECIPHER"),
        (
            "Playfair Cipher",
            "HIDE THE GOLD IN THE TREE STUMP",
            {"key": "PLAYFAIR EXAMPLE"},
            "BMODZBXDNABEKUDMUIXMMOUVIF",
            "HIDETHEGOLDINTHETREXESTUMP",
        ),
        ("Hill Cipher", "HELLO", {"matrix": "3,3;2,5"}, "HIOZHN", "HELLOX"),
        ("Vigenere Cipher", "HELLO", {"key": "KEY"}, "RIJVS", "HELLO"),
        ("Autokey Cipher", "ATTACKATDAWN", {"key": "QUEEN"}, "QNXEPKTMDCGN", "ATTACKATDAWN"),
        ("Rail Fence Cipher", "HELLO", {"rails": "2"}, "HLOEL", "HELLO"),
        (
            "Columnar Transposition",
            "WEAREDISCOVEREDFLEEATONCE",
            {"key": "ZEBRAS"},
            "EVLNACDTESEAROFODEECWIREE",
            "WEAREDISCOVEREDFLEEATONCE",
        ),
        (
            "Double Columnar",
            "WEAREDISCOVEREDFLEEATONCE",
            {"key1": "ZEBRAS", "key2": "CIPHER"},
            "EDREEAEDRNSOIVTOCLEFWCAEE",
            "WEAREDISCOVEREDFLEEATONCE",
        ),
        ("RSA", "CAT", {"p": "3", "q": "11", "e": "3", "d": "7"}, "8, 0, 28", "CAT"),
        (
            "DNA Encryption",
            "HELLO WORLD",
            {"key": "MYSECRETKEY"},
            "AATTATGAATGGAACTAAGATGACATACATCGATCTAACTATGT",
            "HELLO WORLD",
        ),
    ],
)
def test_gui_adapters_encrypt_and_decrypt_examples(
    name, text, keys, ciphertext, expected_plaintext
):
    assert run_algorithm(name, "encrypt", text, keys) == ciphertext
    assert run_algorithm(name, "decrypt", ciphertext, keys) == expected_plaintext


def test_vernam_adapter_preserves_existing_non_round_trip_behavior():
    keys = {"key": "XMCKL"}
    ciphertext = run_algorithm("Vernam Cipher", "encrypt", "HELLO", keys)

    assert ciphertext == "_IH@B"
    assert run_algorithm("Vernam Cipher", "decrypt", ciphertext, keys) == "JEF6K"


def test_all_home_page_algorithms_have_gui_specs():
    assert len(ALGORITHMS) == 13
    assert set(ALGORITHMS) == {
        "Caesar Cipher",
        "Multiplicative Cipher",
        "Affine Cipher",
        "Playfair Cipher",
        "Hill Cipher",
        "Vigenere Cipher",
        "Autokey Cipher",
        "Vernam Cipher",
        "Rail Fence Cipher",
        "Columnar Transposition",
        "Double Columnar",
        "RSA",
        "DNA Encryption",
    }


@pytest.mark.parametrize(
    ("name", "text", "keys", "error"),
    [
        ("Caesar Cipher", "", {"shift": "3"}, "Input text is required."),
        ("Caesar Cipher", "HELLO", {"shift": "nope"}, "Shift must be an integer."),
        ("Multiplicative Cipher", "HELLO", {"multiplier": "5"}, "supports only multiplier = 3"),
        ("Affine Cipher", "HELLO", {"a": "3", "b": "8"}, "supports only a = 5"),
        ("Hill Cipher", "HELLO", {"matrix": "1,a;2,3"}, "Enter the Hill key as integers"),
        ("RSA", "CAT", {"p": "3", "q": "11", "e": "2", "d": "7"}, "RSA exponents"),
    ],
)
def test_gui_adapters_report_invalid_inputs(name, text, keys, error):
    with pytest.raises(ValueError, match=error):
        run_algorithm(name, "encrypt", text, keys)
