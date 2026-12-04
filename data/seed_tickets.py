"""Creates data/tickets.db.  Run from the project root:  python data/seed_tickets.py"""
import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tickets.db")

# (ticket_id, category, issue_type, description, resolution, status)
TICKETS = [
    ("T-101", "connectivity", "Slow mobile data",
     "Customer says mobile internet has been very slow for two days, pages take ages to load.",
     "Checked the area for outages (none). Asked the customer to switch airplane mode on for 30 seconds, then reset network settings. Speeds returned to normal. Also advised moving from 3G-only mode to automatic 4G/5G.",
     "resolved"),
    ("T-102", "connectivity", "Slow data after reaching limit",
     "Internet became extremely slow in the middle of the month even though signal bars are full.",
     "Found the monthly high-speed data allowance was used up, so speed was throttled. Customer bought a 5 GB data add-on in the MyTelecom app and speed was restored immediately.",
     "resolved"),
    ("T-103", "connectivity", "Dropped calls",
     "Calls keep cutting off after 1 to 2 minutes, mostly when the customer is at home.",
     "Home area had weak indoor coverage. Enabled Wi-Fi calling on the handset and the customer connected to home Wi-Fi. Calls stopped dropping.",
     "resolved"),
    ("T-104", "connectivity", "Dropped calls after phone update",
     "After a phone software update, calls disconnect randomly and the call quality is poor.",
     "Updated the carrier settings and VoLTE profile on the phone, then restarted it. Customer confirmed calls were stable for a full day.",
     "resolved"),
    ("T-105", "connectivity", "No signal in basement",
     "Customer gets no network signal inside the office basement.",
     "Confirmed the building has a known coverage gap. Advised Wi-Fi calling and logged a coverage complaint for the network team. No further action possible on the SIM.",
     "resolved"),
    ("T-201", "roaming", "Activate international roaming",
     "Customer travelling to another country next week and wants to use their phone abroad.",
     "Activated the international roaming service on the account, which takes about 15 minutes. Customer was told to turn on Data Roaming in the phone settings after landing and to pick a roaming pack in the app.",
     "resolved"),
    ("T-202", "roaming", "Roaming charge despite bundle",
     "Customer was charged roaming fees abroad although a roaming bundle was active.",
     "The bundle covered only Europe but the customer was in a non-covered country, so standard rates applied. Explained the coverage list. As a goodwill gesture, credited 50 percent of the charge back to the account.",
     "resolved"),
    ("T-203", "roaming", "Roaming bundle not applied",
     "Bought a roaming pack but the data was still billed at normal roaming rates.",
     "The pack was bought after the data session had started. Re-applied the pack from the back end and reversed the pay-as-you-go charges. Advised buying the pack before travelling.",
     "resolved"),
    ("T-204", "roaming", "Cannot connect abroad",
     "Customer landed overseas and the phone shows no service.",
     "Data roaming was switched off and network selection was manual. Switched network selection to automatic and enabled Data Roaming. Phone registered on a partner network.",
     "resolved"),
    ("T-301", "billing", "Bill higher than usual",
     "Customer says this month's bill is much higher than normal.",
     "Reviewed the itemised bill. The increase was due to a one-time device instalment and an out-of-bundle premium SMS service. Removed the premium service and explained the instalment.",
     "resolved"),
    ("T-302", "billing", "Double charge on bill",
     "Customer sees the same recharge charged twice on the bill.",
     "Confirmed a duplicate payment caused by a payment gateway retry. Refunded the duplicate amount, which appears within 5 to 7 working days.",
     "resolved"),
    ("T-303", "billing", "Unknown charge on bill",
     "There is a charge called 'value added service' that the customer never requested.",
     "Found a caller tune subscription activated through a promotional offer. Cancelled the subscription and refunded the last month's fee.",
     "resolved"),
    ("T-401", "sim", "SIM not detected after restart",
     "Phone shows 'SIM not detected' after every restart, it worked yesterday.",
     "Asked the customer to power off, remove the SIM, clean the gold contacts with a dry cloth and re-insert it firmly. SIM was detected. A free replacement SIM was offered in case the issue returns.",
     "resolved"),
    ("T-402", "sim", "SIM damaged, invalid SIM message",
     "Phone says 'Invalid SIM' and the SIM card has a visible crack.",
     "SIM was physically damaged. Arranged a free SIM replacement at the nearest store, keeping the same number. New SIM was active within 2 hours.",
     "resolved"),
    ("T-403", "sim", "SIM PIN locked",
     "Customer entered a wrong SIM PIN three times and the SIM is locked.",
     "Verified the customer's identity, then gave the PUK code. Customer entered the PUK and set a new 4 digit PIN.",
     "resolved"),
    ("T-501", "device", "Enable Wi-Fi calling",
     "Customer wants to make calls over home Wi-Fi because mobile coverage is weak indoors.",
     "Checked the handset is supported. Guided the customer to Settings, then Mobile Network, then Wi-Fi Calling, and switched it on. Added the emergency address when prompted. Test call worked.",
     "resolved"),
    ("T-502", "device", "Unlock phone for another network",
     "Customer wants to use the phone with another operator's SIM.",
     "Confirmed the device is fully paid and 60 days old. Sent the unlock code by SMS and explained how to enter it after inserting the other SIM.",
     "resolved"),
    ("T-503", "device", "Unlock refused, device on instalment",
     "Customer asked for a network unlock but the request was rejected.",
     "The phone still had unpaid instalments, so unlock was not allowed. Explained that unlock is possible after the last instalment is paid and gave the remaining balance.",
     "resolved"),
    ("T-601", "messaging", "Cannot send text messages",
     "Customer can receive SMS but cannot send any.",
     "The SMS service centre number was blank in the phone settings. Entered the correct service centre number and sending worked.",
     "resolved"),
    ("T-602", "account", "Forgot voicemail PIN",
     "Customer cannot remember the voicemail PIN.",
     "Reset the voicemail PIN to the default after identity verification and told the customer how to change it.",
     "resolved"),
    ("T-701", "connectivity", "Intermittent outage in area",
     "Several customers report no network in one neighbourhood.",
     "Network team is repairing a tower fault. Ticket is still being worked on.",
     "open"),
]


def main():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("DROP TABLE IF EXISTS tickets")
    conn.execute("""
        CREATE TABLE tickets (
            ticket_id   TEXT PRIMARY KEY,
            category    TEXT,
            issue_type  TEXT,
            description TEXT,
            resolution  TEXT,
            status      TEXT
        )
    """)
    conn.executemany("INSERT INTO tickets VALUES (?, ?, ?, ?, ?, ?)", TICKETS)
    conn.commit()
    resolved = conn.execute("SELECT COUNT(*) FROM tickets WHERE status='resolved'").fetchone()[0]
    conn.close()
    print(f"Created {DB_PATH} with {len(TICKETS)} tickets ({resolved} resolved).")


if __name__ == "__main__":
    main()