# Appointment Booking System - Python
# Built by Reshoketswe Rammutla
# For South African clinics, pharmacies and admin offices
# Based on real admin experience at Dis-Chem Pharmacy

import csv
import os
from datetime import datetime

FILE = "appointments.csv"
FIELDS = ["Date", "Time", "Client Name", "Phone", "Service", "Status"]

SERVICES = {
    "1": "Baby Clinic - R150",
    "2": "Blood Pressure Check - R80",
    "3": "Flu Vaccine - R250",
    "4": "General Consultation - R300",
    "5": "Admin / Paperwork Help - R200"
}

def init_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()

def load_appointments():
    with open(FILE, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def save_appointments(rows):
    with open(FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)

def is_slot_taken(date_str, time_str):
    rows = load_appointments()
    for r in rows:
        if r["Date"] == date_str and r["Time"] == time_str and r["Status"] == "Booked":
            return True
    return False

def book_appointment():
    print("\n--- Book Appointment ---")
    print("Services:")
    for k, v in SERVICES.items():
        print(f"{k}. {v}")
    choice = input("Choose service (1-5): ")
    service = SERVICES.get(choice, "General Consultation - R300")

    date_str = input("Date (YYYY-MM-DD e.g. 2026-12-10): ")
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
    except:
        print("❌ Invalid date. Use YYYY-MM-DD")
        return

    time_str = input("Time (HH:MM 24h e.g. 14:30): ")
    try:
        datetime.strptime(time_str, "%H:%M")
    except:
        print("❌ Invalid time. Use HH:MM e.g. 14:30")
        return

    if is_slot_taken(date_str, time_str):
        print(f"❌ Sorry, {date_str} at {time_str} is already booked. Please choose another time.")
        return

    name = input("Client Name: ")
    phone = input("Phone (e.g. 082 123 4567): ")

    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow({
            "Date": date_str,
            "Time": time_str,
            "Client Name": name,
            "Phone": phone,
            "Service": service,
            "Status": "Booked"
        })
    print(f"✅ Booked! {name} - {service} on {date_str} at {time_str}")

def view_day():
    date_str = input("\nEnter date to view (YYYY-MM-DD): ")
    rows = load_appointments()
    found = [r for r in rows if r["Date"] == date_str and r["Status"] == "Booked"]
    if not found:
        print(f"No appointments on {date_str}")
        return
    print(f"\n--- Appointments for {date_str} ---")
    for r in sorted(found, key=lambda x: x["Time"]):
        print(f"{r['Time']} - {r['Client Name']} | {r['Service']} | {r['Phone']}")

def cancel_appointment():
    print("\n--- Cancel Appointment ---")
    date_str = input("Date (YYYY-MM-DD): ")
    time_str = input("Time (HH:MM): ")
    name = input("Client Name: ")

    rows = load_appointments()
    updated = []
    cancelled = False
    for r in rows:
        if r["Date"] == date_str and r["Time"] == time_str and r["Client Name"].lower() == name.lower() and r["Status"] == "Booked":
            r["Status"] = "Cancelled"
            cancelled = True
        updated.append(r)

    if cancelled:
        save_appointments(updated)
        print("✅ Appointment cancelled.")
    else:
        print("❌ Not found. Check date, time and name.")

def daily_summary():
    rows = load_appointments()
    booked = [r for r in rows if r["Status"] == "Booked"]
    print(f"\n--- Summary ---")
    print(f"Total Booked: {len(booked)}")
    print(f"Total Cancelled: {len(rows) - len(booked)}")
    if booked:
        print("\nNext 5 Upcoming:")
        for r in sorted(booked, key=lambda x: (x["Date"], x["Time"]))[:5]:
            print(f"{r['Date']} {r['Time']} - {r['Client Name']} - {r['Service']}")

def main():
    init_file()
    while True:
        print("\n=== APPOINTMENT BOOKING SYSTEM ===")
        print("1. Book Appointment")
        print("2. View Appointments for a Day")
        print("3. Cancel Appointment")
        print("4. Daily Summary")
        print("5. Exit")
        choice = input("Choose (1-5): ")
        if choice == "1":
            book_appointment()
        elif choice == "2":
            view_day()
        elif choice == "3":
            cancel_appointment()
        elif choice == "4":
            daily_summary()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
