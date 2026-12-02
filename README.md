# CryptoLab – Cryptography Algorithms Application

CryptoLab is a Tkinter desktop application for learning about and experimenting with classical, transposition, educational RSA, and DNA-style encoding algorithms. Select an algorithm, provide text and key parameters, encrypt or decrypt, inspect the result, copy it, or clear the work area.

The project is intended for students and developers studying cryptographic concepts. The GUI adapters validate inputs and connect the interface to the existing cipher implementations. This is an educational project, not a production security tool.

## Table of Contents

- [Features](#features)
- [Implemented Cryptographic Algorithms](#implemented-cryptographic-algorithms)
- [Algorithm Source Inventory](#algorithm-source-inventory)
- [Technologies and Tools](#technologies-and-tools)
- [Project Architecture](#project-architecture)
- [Installation and Setup](#installation-and-setup)
- [Running the Application](#running-the-application)
- [How to Use CryptoLab](#how-to-use-cryptolab)
- [Testing and Validation](#testing-and-validation)
- [Project Structure and Team Collaboration](#project-structure-and-team-collaboration)
- [Limitations and Known Issues](#limitations-and-known-issues)
- [Security and Educational Disclaimer](#security-and-educational-disclaimer)
- [Author and Repository](#author-and-repository)
- [License](#license)

## Features

- Select from 13 cryptographic algorithms in a card-based Tkinter interface.
- Encrypt or decrypt text with algorithm-specific key fields.
- Provide default key values that can be replaced by the user.
- Validate missing input, invalid numeric values, unsupported fixed parameters, malformed matrices, and malformed ciphertext.
- Display operation results in a dedicated read-only output area.
- Copy the generated output to the system clipboard.
- Clear the input and result fields.
- Navigate between the algorithm catalog and individual algorithm pages.
- Return to the algorithm catalog with the back button.
- Review a short algorithm-specific note where implementation limitations or special input rules apply.

## Implemented Cryptographic Algorithms

The algorithms listed below are the 13 selectable entries in the application's adapter registry. The GUI-facing adapter handles input normalization and validation; the `algorithms/` modules provide the cipher functions and supporting operations.

| Algorithm | Category | Concept and operation | Required key or parameter | Supported input and limitations |
|---|---|---|---|---|
| Caesar Cipher | Classical | Shifts each English letter by a fixed number of positions. Encryption and decryption use opposite shifts. | Integer shift. Default: `3`. | GUI input is normalized to uppercase English letters. Letters only are accepted. |
| Multiplicative Cipher | Classical | Multiplies each letter position by a fixed multiplier modulo 26. | Multiplier. The existing implementation is limited to `3`; GUI encryption and decryption reject other values. | GUI input is normalized to uppercase English letters. |
| Affine Cipher | Classical | Applies `(a * position + b) mod 26` for encryption and the modular inverse operation for decryption. | Multiplier `a` and offset `b`. The existing implementation is limited to `a = 5`. Default b: `8`. | GUI input is normalized to uppercase English letters. |
| Playfair Cipher | Classical | Encrypts prepared letter digraphs using a 5x5 key square generated from an English-letter keyword. | Keyword. Default: `PLAYFAIR EXAMPLE`. | The square combines I and J. Repeated-letter pairs receive X filler; trailing pairs receive X filler. Decryption retains filler characters. |
| Hill Cipher | Classical | Multiplies letter-number blocks by a square matrix modulo 26 and uses the modular inverse matrix to decrypt. | Square 2x2 or larger integer matrix written as comma-separated rows separated by semicolons. Default: `3,3;2,5`. | Spaces are removed. Blocks are padded with X during encryption. Ciphertext length must be divisible by the matrix size, and the matrix must be invertible modulo 26. |
| Vigenere Cipher | Classical | Applies a repeating keyword shift to each English letter. | Keyword. Default: `KEY`. | GUI input is normalized to uppercase English letters. |
| Autokey Cipher | Classical | Uses an initial keyword and then plaintext-derived key characters during encryption. | Initial keyword. Default: `QUEEN`. | GUI input is normalized to uppercase English letters. A GUI-level decryption implementation is provided because the source module primarily exposes encryption. |
| Vernam Cipher | Classical | Applies XOR between letter positions and key positions. | Key containing exactly the same number of letters as the input. Default: `XMCKL`. | GUI input and key use English letters. The existing implementation is not a reliable round-trip; the adapter currently preserves and documents this behavior rather than changing it. |
| Rail Fence Cipher | Transposition | Writes text in a zigzag across a configured number of rails and reads rows to produce ciphertext. | Positive integer rail count. Default: `2`. | The GUI accepts text and requires a rail count greater than zero. |
| Columnar Transposition | Transposition | Reads plaintext in a row grid and emits columns according to keyword alphabetical order. | Keyword. Default: `ZEBRAS`. | The keyword must contain English letters. The implementation preserves the text supplied by the caller. |
| Double Columnar | Transposition | Applies columnar transposition twice, using two separate keyword parameters. | First and second keywords. Defaults: `ZEBRAS` and `CIPHER`. | Each keyword must contain English letters. Decryption reverses the two transposition passes. |
| RSA | Educational modern cipher | Encodes each A-Z letter as a number and performs modular exponentiation with public and private exponents. | Distinct primes `p` and `q`, public exponent `e`, private exponent `d`. Defaults: `3`, `11`, `3`, `7`. | GUI plaintext is restricted to A-Z. Ciphertext is displayed as comma-separated integers. Parameters are validated for primes, modulus, and exponent relationships. |
| DNA Encryption | Special encoding/XOR | Converts ASCII text to 8-bit binary, XORs it with a repeated text-key bit sequence, and maps pairs of bits to A, T, C, or G. | ASCII text key. Default: `MYSECRETKEY`. | Encryption/decryption use ASCII text and an ASCII key. Decryption ciphertext must contain only A, T, C, or G and have a length divisible by four. |

### Algorithm Source Inventory

The selectable algorithms are implemented across these source files:

| Application entry | Source file | Notes |
|---|---|---|
| Caesar Cipher | `algorithms/caesar.py` | The GUI adapter uses the source function with opposite shift signs for encryption and decryption. |
| Multiplicative Cipher | `algorithms/multiplicative.py` | The effective module function is the decryption form for the fixed multiplier 3; the adapter derives the inverse mapping for encryption. |
| Affine Cipher | `algorithms/affine.py` | The effective module function decrypts with fixed multiplier 5; the adapter derives the corresponding encryption mapping. |
| Playfair Cipher | `algorithms/playfair.py` | Builds the key square and transforms letter pairs. |
| Hill Cipher | `algorithms/hill.py` | Implements matrix validation, encryption, and decryption. |
| Vigenere Cipher | `algorithms/vigenere.py` | Implements repeating-key encryption and decryption. |
| Autokey Cipher | `algorithms/autokey.py` | Provides encryption; the GUI adapter supplies decryption. |
| Vernam Cipher | `algorithms/vernam.py` | Implements the existing XOR-based letter operations; see its documented round-trip limitation below. |
| Rail Fence Cipher | `algorithms/rail_fence.py` | Implements zigzag encryption and decryption. |
| Columnar Transposition | `algorithms/columnar.py` | Implements single-pass columnar transposition. |
| Double Columnar | `algorithms/double_columnar.py` | Applies the columnar implementation twice. |
| RSA | `algorithms/rsa.py` | Provides letter/number conversion helpers and a demonstration. The GUI adapter performs parameter validation and modular exponentiation. |
| DNA Encryption | `algorithms/dna.py` | Provides bit, XOR, and DNA-symbol conversion functions used by the adapter. |

`algorithms/utils.py` contains shared mathematical and text helpers. `algorithms/tempCodeRunnerFile.py` is a standalone scratch file containing a separate Hill-cipher implementation; it is not selected by the application and imports NumPy and SymPy. Those packages are not required to run the CryptoLab GUI.

### Vernam Limitation

The Vernam source implementation in `algorithms/vernam.py` and its GUI adapter do not reliably round-trip. With plaintext `HELLO` and key `XMCKL`, the current adapter produces ciphertext `_IH@B`; decrypting that result produces `JEF6K`, not `HELLO`. This behavior is preserved and documented rather than changed.

## Technologies and Tools

- Python 3.9 or later (the source uses built-in generic type annotations)
- Tkinter for the desktop graphical user interface
- Python standard library for the application and runtime cipher paths
- pytest for automated tests
- NumPy and SymPy are imported only by the standalone `algorithms/tempCodeRunnerFile.py` scratch file.

The repository currently has no dependency manifest. Tkinter is normally supplied with Python, but its availability depends on the operating system and Python distribution. Install pytest only if you want to run the tests. The tests recorded in this README were run with Python 3.14.6; the GUI itself was not launched during this documentation update.

## Project Architecture

The application follows a small split between the GUI, GUI-facing algorithm adapters, and the algorithm implementation package:

1. `main.py` creates `CryptoLabApp` and starts the Tkinter event loop.
2. `gui/main_window.py` owns the main window and switches between the home and algorithm pages.
3. `gui/home_page.py` presents the algorithm catalog.
4. `gui/algorithm_page.py` renders input fields, key fields, action buttons, validation error dialogs, and the result area.
5. `gui/algorithm_adapters.py` validates GUI values and connects the GUI to functions in `algorithms/`; it also supplies some operations missing from the source modules.
6. `algorithms/` contains the cipher functions, supporting helpers, and a standalone scratch file.
7. `tests/` contains pytest coverage for adapters and core algorithms.

```text
cryptolab/
├── main.py
├── README.md
├── algorithms/
│   ├── affine.py
│   ├── autokey.py
│   ├── caesar.py
│   ├── columnar.py
│   ├── dna.py
│   ├── double_columnar.py
│   ├── hill.py
│   ├── multiplicative.py
│   ├── playfair.py
│   ├── rail_fence.py
│   ├── rsa.py
│   ├── tempCodeRunnerFile.py
│   ├── utils.py
│   ├── vernam.py
│   └── vigenere.py
├── gui/
│   ├── algorithm_adapters.py
│   ├── algorithm_page.py
│   ├── home_page.py
│   ├── main_window.py
│   └── theme.py                 # currently empty
└── tests/
    ├── test_adapter_edge_cases.py  # currently empty
    ├── test_algorithms.py
    ├── test_gui_adapters.py
    └── test_gui_page_actions.py    # currently empty
```

There are no `__init__.py` package files or dependency manifest in the current workspace. The empty test files shown above contain no collected tests.

## Installation and Setup

### Prerequisites

- Python 3.9 or newer
- Tkinter support in the selected Python installation
- pytest for running tests

Tkinter availability can vary on Linux distributions. Install the distribution-specific Python Tk package when Tkinter cannot be imported.

### Clone and prepare the project

```bash
git clone https://github.com/MennaAtteya/crypto_project.git
cd crypto_project
```

Create and activate a virtual environment:

**Windows**

```bat
py -m venv .venv
.venv\Scripts\activate
```

**Linux or macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install pytest if it is not already available:

```bash
python -m pip install pytest
```

## Running the Application

From the repository root, run:

```bash
python main.py
```

The application opens an 1100x750 desktop window with a minimum size of 900x650.

## How to Use CryptoLab

1. Launch the application with `python main.py`.
2. Review the algorithm catalog on the home page.
3. Select an algorithm card or use its **Open Algorithm** button.
4. Enter the text in the **Input Text** field.
5. Review and update the displayed key or parameter fields.
6. Click **Encrypt** or **Decrypt**.
7. If input validation fails, read the displayed error dialog and correct the values.
8. Read the result in the **Result** field.
9. Use **Copy Result** to copy the result to the clipboard.
10. Use **Clear** to remove input and output text.
11. Use **< Back to Home** to return to the algorithm catalog.

When switching algorithms, the application creates a new algorithm page with that algorithm's own fields and defaults.

## Testing and Validation

Run the complete automated test suite from the repository root:

```bash
python -m pytest -q
```

The automated tests verify:

- Hill cipher encryption and decryption against an expected example.
- Known encrypt/decrypt examples for 12 adapters, plus the observed Vernam output.
- Presence and uniqueness of all 13 algorithm entries in the adapter registry.
- Selected validation failures, including missing text, invalid numeric values, unsupported fixed parameters, malformed Hill matrix input, and RSA parameters.

The complete current suite contains 21 tests and passed in the inspected environment (`21 passed`). These are algorithm and adapter tests, not automated GUI interaction tests. The two empty test files in the tree are not collected as tests.

The Tkinter application was not launched as part of this documentation update. GUI launch and interaction require a usable desktop display and should be checked manually.

## Project Structure and Team Collaboration

- GUI code: `gui/`
- Algorithm implementations: `algorithms/`
- Application entry point: `main.py`
- GUI-to-algorithm integration: `gui/algorithm_adapters.py`
- Automated tests: `tests/`
- Project documentation: `README.md`

Before changing behavior:

- Confirm whether the change belongs in the algorithm implementation or in GUI validation.
- Read the relevant implementation and adapter together.
- Add or update a focused pytest test.
- Run `python -m pytest -q`.
- Do not silently normalize or alter cryptographic source behavior in an unrelated GUI change.

The algorithm modules contain educational demonstrations and, in some files, import-time example output. The adapter suppresses module import output so that it does not appear in the Tkinter application terminal unexpectedly.

## Limitations and Known Issues

- Vernam encryption/decryption does not reliably round-trip the source examples.
- Playfair decryption retains inserted X filler characters.
- Hill encryption pads incomplete blocks with X.
- Affine and multiplicative GUI support is restricted to fixed existing source parameters.
- RSA is small educational integer RSA and is restricted to A-Z letter values.
- Transposition and classical cipher behavior depends on source-specific normalization and may not remove or reconstruct all punctuation in the same way.
- DNA encryption works with ASCII text and repeated text-key bits.
- Rail Fence encryption does not handle a one-rail key for multi-character input. For example, encrypting `AB` with `rails = 1` raises `IndexError` in the existing source; the adapter accepts this positive value, and the page only handles `ValueError`. This limitation is documented without changing the cipher implementation.
- Some source modules contain import-time demonstration output; the adapter suppresses standard output while importing them.
- Some algorithm files contain non-English or garbled demonstration comments/messages. They were not changed as part of this documentation work.
- The repository has no packaging metadata or dependency manifest.
- The GUI is designed for desktop use and may require manual resizing rather than responsive browser-style layouts.

## Security and Educational Disclaimer

CryptoLab demonstrates and compares cryptographic concepts. Its classical ciphers, educational RSA implementation, custom Vernam implementation, DNA-style encoding, and transposition ciphers are not suitable replacements for modern production encryption.

Do not use this application to protect passwords, keys, personal data, confidential communications, financial information, or any other sensitive information. No independent production security certification or cryptographic design audit is claimed.

## Author and Repository

Author: Menna A.

Repository: [https://github.com/MennaAtteya/crypto_project](https://github.com/MennaAtteya/crypto_project)

## License

No license file or confirmed software license is present in this repository. No license is claimed by this README.