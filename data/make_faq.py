"""Creates data/faq.csv.  Run from the project root:  python data/make_faq.py"""
import csv
import os

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "faq.csv")

FAQ = [
    (1, "connectivity", "Why is my mobile internet so slow?",
     "Slow data is usually caused by a weak signal, a used-up high-speed data allowance, or network congestion. Restart the phone, toggle airplane mode, check your remaining data in the MyTelecom app, and make sure network mode is set to automatic 4G/5G."),
    (2, "connectivity", "My calls keep dropping. What should I do?",
     "Restart your phone, update carrier settings, and check coverage at your location. If you are indoors, turn on Wi-Fi calling. If calls still drop, call 611 so we can check your line."),
    (3, "connectivity", "How do I reset my network settings?",
     "On most phones go to Settings, then System or General, then Reset, then Reset Network Settings. This clears saved Wi-Fi networks and Bluetooth pairings but does not delete your data."),
    (4, "connectivity", "How do I check my remaining data?",
     "Open the MyTelecom app and tap Usage, or dial *121# from your phone to see your data, minutes and SMS balance."),
    (5, "roaming", "How do I activate international roaming?",
     "Open the MyTelecom app, go to Services, then International Roaming, and tap Activate. It takes about 15 minutes. After landing, turn on Data Roaming in your phone settings and choose a roaming pack."),
    (6, "roaming", "Which countries does my roaming bundle cover?",
     "Each roaming bundle lists its covered countries in the app under Roaming Packs. Using data in a country that is not on the list is charged at standard roaming rates."),
    (7, "roaming", "I was charged for roaming but had a bundle active. Why?",
     "This usually happens when you are in a country not covered by the bundle, the bundle expired, or the data session began before the bundle was bought. Check the bundle's country list and validity, then contact 611 to review the charge."),
    (8, "roaming", "How do I turn off international roaming?",
     "Open the MyTelecom app, go to Services, then International Roaming, and tap Deactivate. You should also turn off Data Roaming on your phone."),
    (9, "billing", "Why is my bill higher than usual this month?",
     "Common reasons are device instalments, out-of-bundle usage, premium SMS or value added services, and roaming charges. Open Bill Details in the MyTelecom app for an itemised view."),
    (10, "billing", "How do I get an itemised bill?",
     "In the MyTelecom app go to Billing, then Bill Details, then Download Itemised Bill. It is emailed to you as a PDF."),
    (11, "billing", "I was charged twice for the same payment. What now?",
     "Duplicate payments are refunded automatically within 5 to 7 working days. If you do not see the refund after that, call 611 with your payment reference."),
    (12, "billing", "How do I cancel a value added service?",
     "Go to the MyTelecom app, then Services, then Active Subscriptions, and tap Cancel on the service. Charges stop from the next billing cycle."),
    (13, "sim", "My phone shows SIM not detected after a restart.",
     "Switch the phone off, remove the SIM, clean the gold contacts with a dry cloth, re-insert it firmly and power on. If the message stays, request a free SIM replacement at a store or through the app."),
    (14, "sim", "How do I get a replacement SIM?",
     "Visit any store with a photo ID or order one in the MyTelecom app under SIM Services. Your number stays the same and the new SIM activates within 2 hours."),
    (15, "sim", "My SIM is PIN locked. How do I unlock it?",
     "After three wrong PIN attempts the SIM asks for a PUK code. Call 611, verify your identity and we will give you the PUK. Entering a wrong PUK ten times blocks the SIM permanently."),
    (16, "device", "How do I enable Wi-Fi calling?",
     "Go to Settings, then Mobile Network, then Wi-Fi Calling and switch it on. You may be asked to confirm an emergency address. Your phone must support Wi-Fi calling and be connected to Wi-Fi."),
    (17, "device", "How do I unlock my phone for another network?",
     "Your phone can be unlocked if it is fully paid for and at least 60 days old. Request the unlock code in the MyTelecom app or by calling 611, then enter it after inserting the other SIM."),
    (18, "device", "Can I unlock a phone I am still paying instalments on?",
     "No. A device can only be unlocked after the last instalment has been paid."),
    (19, "messaging", "I cannot send text messages. What should I check?",
     "Check that your SMS service centre number is set in the messaging settings, that you have SMS balance, and that airplane mode is off. Restart the phone and try again."),
    (20, "account", "How do I change my voicemail PIN?",
     "Dial your voicemail number, choose Settings, then Change PIN. If you forgot the PIN, call 611 to have it reset after identity verification."),
    (21, "account", "How do I contact customer care?",
     "Dial 611 from your mobile, or use Help in the MyTelecom app to chat with an agent."),
]

with open(PATH, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "category", "question", "answer"])
    writer.writerows(FAQ)
print(f"Created {PATH} with {len(FAQ)} FAQ entries.")