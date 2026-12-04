"""Creates data/telecom_guide.pdf (one topic per page).  Run: python data/generate_pdf.py"""
import os
from fpdf import FPDF

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "telecom_guide.pdf")

SECTIONS = [
    ("1. Getting Started with MyTelecom",
     "The MyTelecom app is the fastest way to manage your mobile service. After logging in with your mobile number and one-time password you can check your balance, buy data add-ons, pay bills, activate services and chat with an agent.\n\n"
     "To check your balance quickly, dial *121# from your phone. The screen shows your data, minutes and SMS balance and the date your plan renews.\n\n"
     "For help at any time, dial 611 from your mobile or tap Help in the app."),
    ("2. Mobile Internet and Slow Speeds",
     "If your mobile internet is slow, try these steps in order.\n\n"
     "Step 1: Turn airplane mode on for 30 seconds, then off.\n"
     "Step 2: Restart your phone.\n"
     "Step 3: Open Usage in the MyTelecom app and check that you have not used your high-speed data allowance. After the allowance is used, speeds are reduced until your plan renews or you buy a data add-on.\n"
     "Step 4: Set Network Mode to Automatic (4G/5G). A phone locked to 3G is much slower.\n"
     "Step 5: Reset network settings under Settings, System, Reset. This does not delete personal data.\n\n"
     "If the problem continues at several locations, call 611 so that we can check your line for faults."),
    ("3. Call Quality and Dropped Calls",
     "Dropped calls are most often caused by weak indoor coverage, outdated carrier settings or a faulty SIM.\n\n"
     "Update your phone software, because updates include carrier settings and VoLTE profiles. Make sure VoLTE (HD Voice) is switched on under Mobile Network.\n\n"
     "If you have weak signal at home or at work, switch on Wi-Fi calling. Calls then travel over your Wi-Fi connection and do not depend on tower signal.\n\n"
     "Known coverage gaps such as basements and lifts cannot be fixed on the SIM. Report them to 611 so the network team can plan improvements."),
    ("4. Wi-Fi Calling Setup",
     "Wi-Fi calling lets you make and receive calls and SMS over any Wi-Fi network at no extra cost.\n\n"
     "To enable it, go to Settings, then Mobile Network, then Wi-Fi Calling, and switch it on. You will be asked to confirm an emergency address, because emergency services use it when you call from Wi-Fi.\n\n"
     "Your phone must support Wi-Fi calling and must be connected to Wi-Fi. When the feature is active the status bar shows Wi-Fi Calling next to the carrier name."),
    ("5. International Roaming",
     "Activating roaming: open MyTelecom, tap Services, then International Roaming, then Activate. Activation takes about 15 minutes. Do this before you travel.\n\n"
     "After landing, turn on Data Roaming in your phone settings and set network selection to Automatic. Buy a roaming pack before you start using data, because a data session that started before the pack is bought is charged at standard roaming rates.\n\n"
     "Each roaming pack covers only the countries listed in the app. Using data in a country that is not listed is charged at standard rates, even if a pack is active.\n\n"
     "To avoid surprise charges, turn off Data Roaming when you do not need it, and deactivate roaming after you return."),
    ("6. Understanding Your Bill",
     "Your bill is made up of your monthly plan fee, device instalments, usage outside your bundle, value added services and taxes.\n\n"
     "If the bill is higher than usual, download the itemised bill from Billing, then Bill Details. Look for premium SMS, caller tunes or other subscriptions, roaming usage and one-time charges.\n\n"
     "Duplicate payments are refunded automatically within 5 to 7 working days. Unwanted subscriptions can be cancelled under Services, then Active Subscriptions."),
    ("7. SIM Cards and PIN Codes",
     "If your phone shows SIM not detected or Invalid SIM, switch it off, take out the SIM, clean the gold contacts with a dry cloth and put it back firmly. If the message continues, the SIM may be damaged and you can get a free replacement at any store or in the app. Your number stays the same.\n\n"
     "Your SIM is protected by a PIN. After three wrong attempts it asks for a PUK code, which you can get by calling 611 after identity verification. Ten wrong PUK attempts block the SIM permanently."),
    ("8. Unlocking Your Phone",
     "A phone can be unlocked for use on another network when it is fully paid for and at least 60 days old. Phones with unpaid instalments cannot be unlocked.\n\n"
     "Request the unlock code in the MyTelecom app or by calling 611. You receive the code by SMS. Insert the other operator's SIM, switch the phone on and enter the code when asked."),
]


class Guide(FPDF):
    def header(self):
        self.set_font("Helvetica", "B", 10)
        self.cell(0, 8, "MyTelecom User Guide", align="R")
        self.ln(12)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "", 9)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")


pdf = Guide()
pdf.set_auto_page_break(auto=True, margin=18)

for title, body in SECTIONS:
    pdf.add_page()  # one topic per page, so page numbers work for citations
    pdf.set_font("Helvetica", "B", 16)
    pdf.multi_cell(0, 10, title, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    pdf.set_font("Helvetica", "", 12)
    pdf.multi_cell(0, 7, body, new_x="LMARGIN", new_y="NEXT")

pdf.output(PATH)
print(f"Created {PATH} with {len(SECTIONS)} pages.")