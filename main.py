#!/usr/bin/env python3
import re
import uuid
import argparse
import sys
from pathlib import Path

def parse_vcf(vcf_path):
    """
    Parse VCF file and extract names and birthdays.
    Returns a list of dictionaries: [{'name': str, 'bday': 'YYYYMMDD'}, ...]
    """
    if not Path(vcf_path).is_file():
        raise FileNotFoundError(f"Input file not found: {vcf_path}")

    with open(vcf_path, "r", encoding="utf-8") as f:
        data = f.read()

    cards = data.split("END:VCARD")
    contacts = []

    for card in cards:
        fn_match = re.search(r"FN(?:;[^:]*)?:(.*)", card)
        bday_match = re.search(r"BDAY(?:;VALUE=DATE)?:([0-9-]+)", card)

        if fn_match and bday_match:
            name = fn_match.group(1).strip()
            bday_raw = bday_match.group(1).replace("-", "")

            if len(bday_raw) == 8:          # YYYYMMDD
                bday = bday_raw
            elif len(bday_raw) == 4:        # MMDD only → default year 1900
                bday = "1900" + bday_raw
            else:
                print(f"[Warning] Skipping invalid BDAY for {name}: {bday_raw}")
                continue

            contacts.append({'name': name, 'bday': bday})

    return contacts

def generate_ics_events(contacts):
    """
    Generate ICS VEVENT strings for all contacts.
    """
    events = []
    for contact in contacts:
        event = (
            "BEGIN:VEVENT\n"
            f"UID:{uuid.uuid4()}@local\n"
            f"DTSTART;VALUE=DATE:{contact['bday']}\n"
            "RRULE:FREQ=YEARLY\n"
            f"SUMMARY:{contact['name']}'s Birthday\n"
            "END:VEVENT"
        )
        events.append(event)
    return events

def write_ics(events, output_path):
    """
    Write ICS file with all events.
    """
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("BEGIN:VCALENDAR\nVERSION:2.0\nPRODID:-//vcf2ics//EN\n")
        for e in events:
            f.write(e + "\n")
        f.write("END:VCALENDAR\n")

def print_contacts(contacts):
    """
    Print each contact and birthday in the format: Contact -> Birthday
    """
    print("\nContact Birthdays:\n" + "="*40)
    for c in contacts:
        y, m, d = c['bday'][:4], c['bday'][4:6], c['bday'][6:]
        print(f"{c['name']:<25} -> {y}-{m}-{d}")
    print("="*40 + "\n")

def main():
    parser = argparse.ArgumentParser(
        description="Convert VCF contacts to ICS birthday calendar",
        epilog="Example: python3 vcf2ics.py -i contacts.vcf -o Birthdays.ics"
    )
    parser.add_argument("-i", "--input", default="contacts.vcf",
                        help="Input VCF file (default: contacts.vcf)")
    parser.add_argument("-o", "--output", default="Birthdays.ics",
                        help="Output ICS file (default: Birthdays.ics)")
    args = parser.parse_args()

    try:
        contacts = parse_vcf(args.input)
        if not contacts:
            print(f"No valid birthdays found in '{args.input}'. Exiting.")
            sys.exit(0)

        print_contacts(contacts)
        events = generate_ics_events(contacts)
        write_ics(events, args.output)

        print(f"Successfully converted {len(events)} birthdays")
        print(f"Output ICS file: '{args.output}'\n")

    except FileNotFoundError as e:
        print(f"[Error] {e}")
        sys.exit(1)
    except Exception as e:
        print(f"[Unexpected Error] {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

