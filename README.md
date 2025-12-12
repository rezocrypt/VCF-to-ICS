# VCF to ICS Birthday Converter

A simple Python script to convert contacts stored in a **VCF (vCard) file** into a **calendar (ICS) file** containing birthdays. (Thanks to ChatGPT for saving hours).

---

## Features

* Extracts **names** and **birthdays** from VCF contacts.
* Generates **all-day, yearly recurring events** in ICS format.
* Handles **birthdays with missing year** by defaulting to **1900**.
* Prints all contacts and birthdays in the terminal.
* Fully compatible with **Thunderbird, Google Calendar, Apple Calendar, and other iCalendar clients**.
* Clean, ASCII-only terminal output.

---

## Requirements

* Python 3.x
* Works on **Linux Mint**, but should work on any OS with Python 3.

---

## Usage

```bash
python3 vcf2ics.py [options]
```

### Options

* `-i`, `--input` : Input VCF file (default: `contacts.vcf`)
* `-o`, `--output`: Output ICS file (default: `Birthdays.ics`)
* `-h`, `--help`  : Show help message

---

## Examples

1. **Use default filenames**:

```bash
python3 vcf2ics.py
```

* Reads `contacts.vcf`.
* Writes `Birthdays.ics`.
* Prints all contacts in terminal as:

```
Contact Birthdays:
========================================
Alice Smith              -> 1985-03-12
Bob Johnson              -> 1992-07-24
...
========================================
```

2. **Specify input/output files**:

```bash
python3 vcf2ics.py -i mycontacts.vcf -o mybirthdays.ics
```

---

## Notes

* **Missing year in BDAY**:

  * If a contact only has month and day (e.g., `BDAY:0312`), the script uses **1900** as the default year.
  * Example: `BDAY:0312` → `19000312` in ICS.

* **Invalid birthdays**:

  * Skipped with a warning in terminal.

* **No input file or no valid birthdays**:

  * Script prints an error or message and exits cleanly.

---

## Importing the ICS File

1. Open your calendar application (e.g., Thunderbird).
2. Choose **Import Calendar → From File**.
3. Select the generated ICS file.
4. All birthdays appear as **all-day yearly recurring events**.

---

This README is simple, clear, and explains **defaults, missing years, and terminal output**.

