"""Proposed changes to the three legal pages (December 2026 review).

Each change is approved or rejected by Chirag one at a time on the review page.
apply.py applies only the approved ones to content/*.html.

edit = dict(doc, op, start, end=None, html=None)
  doc:   terms | privacy | refunds
  op:    replace (lines start..end inclusive) | delete (start..end) | insert_after (start)
  start/end: the beginning of a line's visible text (unique in that document)
A change has `edits`, or `options` (each with key, label and its own edits) when Chirag must pick.
{DATE} becomes the go-live date; {EMAIL} the contact email chosen in P2.
"""

def P(*paras):
    return "\n".join(f"<p>{x}</p>" for x in paras)

def H(x):
    return f"<p><strong>{x}</strong></p>"

def UL(*items):
    return "<ul>\n" + "\n".join(f"<li>{x}</li>" for x in items) + "\n</ul>"

CHANGES = []
def C(id, doc, section, title, why, edits=None, options=None, recommend=None):
    CHANGES.append(dict(id=id, doc=doc, section=section, title=title, why=why, edits=edits, options=options, recommend=recommend))

# ---------------------------------------------------------------- TERMS OF USE
C("T1", "terms", "Top and bottom", "New “last updated” date and copyright year",
  "The date tells clients which version they agreed to. The app asks everyone to agree again when it changes.",
  edits=[
    dict(doc="terms", op="replace", start="This Terms of Use agreement was last updated", html=P("This Terms of Use agreement was last updated on {DATE}.")),
    dict(doc="terms", op="replace", start="© 2025 Neuroxis", html=P("© 2026 Neuroxis Enterprises (OPC) Private Limited. All Rights Reserved.")),
  ])

C("T2", "terms", "A. Acceptance of Terms", "Name the app and the website correctly",
  "The terms called the app a “mobile application” without naming it. Clients now use the StrongM8 app at app.strongm8.com.",
  edits=[dict(doc="terms", op="replace", start="The terms and conditions set forth below", html=P(
    "The terms and conditions set forth below (“<strong>Terms of Use</strong>”), the Refund Policy (as available on the Website) and the Privacy Policy (as defined below) constitute a legally-binding agreement between StrongM8 and you. These Terms of Use contain provisions that define your legal rights and obligations with respect to (i) your use of the StrongM8 app at app.strongm8.com and the website www.strongm8.com (collectively “<strong>Website</strong>”), including the various functionalities, Internet links, the services offered on the Website and StrongM8’s services available through the Website, and (ii) the purchase/use of the Services (as defined hereunder) made by the users of the Website (each, an “<strong>User</strong>”). The Terms of Use described below incorporate the Privacy Policy and apply to all Users of the Website. The Website is owned and operated by StrongM8."))])

C("T3", "terms", "A. Acceptance of Terms", "Describe the service you actually sell, and how clients agree",
  "The old list (workout tracker, exercise library, community forum, consultation calls) came from the old membership site. It also said clients agree by clicking a button the app doesn’t have.",
  edits=[dict(doc="terms", op="replace", start="You acknowledge that StrongM8 is a unique", html=P(
    "You acknowledge that StrongM8 offers one-to-one online strength and conditioning coaching, including an onboarding consultation, a health and fitness assessment, personalised training programmes, review of your exercise technique videos, weekly check-in calls, messaging with your coach and nutrition guidance (but not meal plans), delivered through the Website (“<strong>Services</strong>”). By using or registering for the Services, and by ticking “I have read and agree to the Terms of Use, the Privacy Policy and the Refund and Returns Policy” in the StrongM8 app, you hereby certify that: (1) you have the authority to enter into these Terms of Use, (2) you authorize the transfer of payment for Services requested through the use of Website, if applicable, and (3) you agree to be bound by all terms and conditions of these Terms of Use and any other documents incorporated by reference herein. If you do not so agree to the foregoing, you should not tick to affirm your acceptance thereof, in which case you are prohibited from accessing or using the Services. If you do not agree to any of the provisions set forth in the Terms of Use, kindly discontinue viewing or accessing the Services on the Website immediately."))])

C("T4", "terms", "A.1 Modifications", "Say that clients are asked to agree again after a big change",
  "That’s what the app now does. Saying so is fairer than “continued use means you accept”.",
  edits=[dict(doc="terms", op="insert_after", start="NEPL reserves the right, in its sole discretion, to change", html=P(
    "If NEPL makes a material change to the Terms of Use, the Privacy Policy or the Refund and Returns Policy, NEPL will tell you in the StrongM8 app and ask you to agree to the updated version before you continue using the Services."))])

C("T5", "terms", "B.2 Membership eligibility", "Who can sign up: adults only, or minors with a guardian?",
  "Under India’s Digital Personal Data Protection Act 2023, health data of anyone under 18 needs verifiable consent from a parent or guardian. If you don’t coach minors, the simplest is 18+ only.",
  options=[
    dict(key="adults", label="18 and over only", edits=[dict(doc="terms", op="replace", start="Use of the Website and the Services is available only to individuals", html=P(
      "Use of the Services is available only to individuals who are at least 18 years old and can form legally binding contracts under applicable law. You represent, acknowledge and agree that you are at least 18 years of age, and that: (a) all registration information that you submit is truthful and accurate, (b) you will maintain the accuracy of such information, and (c) your use of the Website and Services offered through the Website do not violate any applicable law or regulation. Your Account (defined below) may be terminated without warning if we at our discretion, believe that you are under the age of 18 or that you are not complying with any applicable laws, rules or regulations."))]),
    dict(key="guardian", label="Under 18 allowed with a parent or guardian", edits=[dict(doc="terms", op="replace", start="Use of the Website and the Services is available only to individuals", html=P(
      "Use of the Services is available only to individuals who are (i) at least 18 years old and can form legally binding contracts under applicable law, or (ii) under 18 years of age, where a parent or legal guardian has agreed to these Terms of Use and the Privacy Policy on their behalf, has given verifiable consent to the processing of their personal data, and supervises their use of the Services. You represent, acknowledge and agree that you are at least 18 years of age or that your parent or legal guardian has done so on your behalf, and that: (a) all registration information that you submit is truthful and accurate, (b) you will maintain the accuracy of such information, and (c) your use of the Website and Services offered through the Website do not violate any applicable law or regulation. Your Account (defined below) may be terminated without warning if we at our discretion, believe that you are under the age of 18 without such consent or that you are not complying with any applicable laws, rules or regulations."))]),
  ])

C("T6", "terms", "B.2 Membership eligibility", "How accounts work now: waitlist, invitation, sign-in without passwords",
  "The old text described buying without an account and creating a password on the website. The app uses Google sign-in or a one-time email code.",
  edits=[
    dict(doc="terms", op="replace", start="You need not register with NEPL to make a purchase", html=P(
      "You can join the waitlist on the Website without an account. To use the Services you need an account in the StrongM8 app (“<strong>Account</strong>”), which you can create when NEPL offers you a place. You sign in with your Google account or with a one-time code or link sent to your email address; the app does not use passwords. You will be asked for further information, such as your date of birth, health history, test results, measurements and goals, which NEPL needs in order to provide the Services safely.")),
    dict(doc="terms", op="replace", start="You are solely responsible for safeguarding your Account Password", html=P(
      "You are responsible for keeping access to your Account secure, including the email account and Google account you use to sign in. You shall be solely responsible for all activity that occurs on your Account and you shall notify NEPL immediately of any breach of security or any unauthorized use of your Account. Similarly, you shall never use another’s Account without NEPL’s permission. You agree that you will not misrepresent yourself or represent yourself as another user of the Website and/or the Services offered through the Website.")),
  ])

C("T7", "terms", "B.3 No doctor–patient relationship", "Rewrite for a coach who is also a doctor, and remove the “find a test” feature",
  "The old paragraph mentioned a “find a test feature” and booking diagnostic centres, which don’t exist. It also didn’t acknowledge that you’re a medical doctor.",
  edits=[dict(doc="terms", op="replace", start="No licensed medical professional-patient relationship", html=P(
    "Although your coach is a medical doctor, the Services are fitness and wellness coaching. No doctor–patient relationship is created by using the Website or the Services, and NEPL does not diagnose or treat any condition or prescribe medication. Where blood tests, body composition scans or other tests are suggested, you choose where to have them done; any arrangement with a laboratory, diagnostic centre or other provider is between you and them on a principal-to-principal basis, and NEPL is not responsible for their services, availability or results. If your test results or answers suggest that you should see a doctor, you will be told so, and you should do that before starting or continuing training."))])

C("T8", "terms", "K. Responsibility", "Add the health and safety duties from the app’s summary",
  "The app’s terms screen tells clients to report health changes and stop exercises that hurt. The full terms should say the same.",
  edits=[dict(doc="terms", op="insert_after", start="Please note that it is imperative that you provide full and complete details", html=P(
    "You must tell your coach about any health condition, injury, pain, pregnancy, medication or symptom before you start and whenever it changes. Stop any exercise that causes pain, dizziness, chest discomfort, unusual breathlessness or other worrying symptoms, and seek medical help where appropriate. Do not use the Website or the Services for emergencies."))])

C("T9", "terms", "New: C.3 How your coaching is prepared", "Say that AI tools help, and that you approve everything",
  "The app uses Claude (an AI model) to help draft programmes, notes and call prep. Clients should know, and know you review it all.",
  edits=[dict(doc="terms", op="insert_after", start="The foregoing lists of prohibitions provide examples", html=H("3. HOW YOUR COACHING IS PREPARED") + "\n" + P(
    "Your coach uses software tools, including artificial-intelligence tools, to help analyse your logs, test results and check-ins, prepare for calls and draft programmes and notes. These tools process your information as described in the Privacy Policy. Every programme, note or review you receive is reviewed and approved by your coach before it reaches you, and no decision about your coaching is made by an automated tool alone."))])

C("T10", "terms", "New: C.4 Your videos, photos and data", "Clients keep their content, and you won’t use it publicly without permission",
  "Clients upload technique videos and optional progress photos. The old terms didn’t limit what could be done with them.",
  edits=[dict(doc="terms", op="insert_after", start="The foregoing lists of prohibitions provide examples", html=H("4. YOUR VIDEOS, PHOTOS AND DATA") + "\n" + P(
    "You keep ownership of the videos, photos, logs, messages and other information you submit. You give NEPL permission to store and use them only to provide your coaching, to keep records required by law and as the Privacy Policy describes. NEPL will not use your photos, videos or results in marketing, or share them publicly, without your separate written consent."))])

C("T11", "terms", "D. Rules for Users", "Remove the forum posting rules",
  "This section is about public posts, raffles and endorsements on a community forum. There is no forum. The general rules in section C still apply.",
  edits=[dict(doc="terms", op="delete", start="D. Rules for Users", end="In case NEPL realizes that any User is involved")])

C("T12", "terms", "E.1 Purchase of Services", "Describe how joining works: waitlist, onboarding fee, weekly subscription",
  "The old text described browsing plans, a cart and a wishlist on the website shop.",
  edits=[dict(doc="terms", op="replace", start="You can browse the Service plans available", html=P(
    "Places are limited. You can join the waitlist on the Website. When a place is available, NEPL will invite you to the StrongM8 app, where you pay a one-time onboarding fee covering registration, the onboarding call, the health and fitness assessment and the assessment call. When your training plan is ready, you start a weekly subscription in the app. Current prices are shown on the Website and in the app."))])

C("T13", "terms", "E.2 Payment", "Explain automatic weekly renewal, failed payments and notice of price changes",
  "Clients pay by Razorpay subscription (UPI Autopay or card). The terms said nothing about renewal, what happens when a payment fails, or how price changes are announced.",
  options=[
    dict(key=f"{n}", label=f"{n} days’ notice of price changes", edits=[dict(doc="terms", op="insert_after", start="Payment for the purchase of the Services can be made", html=P(
      f"Payments are processed by Razorpay. The weekly subscription renews automatically each week, for example by UPI Autopay or card, until it is cancelled. If a renewal payment fails, you will be asked in the app to pay; if payment is two or more weeks overdue, your plan may be put on hold until it is paid. NEPL will tell you in the app at least {n} days before a price change applies to your subscription, and for UPI Autopay you may be asked to approve a new mandate at the new price."))])
    for n in (14, 7)
  ], recommend="14")

C("T14", "terms", "E.3 Customer support", "Support through the app chat as well as email",
  "Clients now message you in the app. The old text said email only and gave no address.",
  edits=[dict(doc="terms", op="replace", start="NEPL has dedicated customer support", html=P(
    "In case of any query or issue, you can message your coach in the StrongM8 app or email {EMAIL}. NEPL usually endeavours to get back to a User within 48 (forty eight) hours; however, occasional delay may be caused due to certain factors."))])

C("T15", "terms", "F.3 Termination by you", "How to cancel",
  "The old text pointed to an “Account → Cancel Subscription” link on the website, which no longer exists.",
  edits=[dict(doc="terms", op="replace", start="You may cancel your use of the Website and/or the Services", html=P(
    "You may cancel your subscription and/or terminate the Terms of Use with or without cause at any time by messaging your coach in the StrongM8 app or emailing {EMAIL}. If you pay by UPI Autopay, you can also cancel the mandate from your UPI app. Cancellation stops future renewals; refunds follow the Refund and Returns Policy."))])

C("T16", "terms", "F.4 Effect of termination", "Data after cancelling follows the Privacy Policy",
  "The old text let NEPL keep and use all data indefinitely and refused to delete anything. That conflicts with the data-protection law and with the updated Privacy Policy.",
  edits=[dict(doc="terms", op="replace", start="Upon Termination of Service, the following shall occur", html=P(
    "Upon Termination of Service, the following shall occur: all licenses granted to you hereunder will immediately terminate; and you shall promptly destroy all copies of NEPL Data (as defined below), Marks (as defined below) and other content in your possession or control, other than your own data. You further acknowledge and agree that NEPL shall not be liable to you or any third party for any termination of your access to the Website and/or the Services. After termination, NEPL keeps and deletes your personal data as described in the Privacy Policy, and you may ask for a copy, correction or deletion of your data as set out there."))])

C("T17", "terms", "O. Notice", "Notices by app and email",
  "Most notices now go through the app. Clients should also have an email address for formal notices.",
  edits=[dict(doc="terms", op="replace", start="You agree that NEPL may provide you with notices", html=P(
    "You agree that NEPL may provide you with notices, including those regarding changes to the Terms of Use, in the StrongM8 app (including notifications), by email, by regular mail, or by postings on the Website. You may give notice to NEPL by email to {EMAIL} or by written communication to the address mentioned at the start of the Terms of Use."))])

# ---------------------------------------------------------------- PRIVACY POLICY
C("P1", "privacy", "Top", "New “last updated” date, and name the app",
  "Same reason as T1. It also names the StrongM8 app so the policy clearly covers it.",
  edits=[
    dict(doc="privacy", op="replace", start="This Privacy Policy agreement was last updated", html=P("This Privacy Policy agreement was last updated: {DATE}.")),
    dict(doc="privacy", op="replace", start="Neuroxis Enterprises (OPC) Private Limited (“Company”) values", html=P(
      "Neuroxis Enterprises (OPC) Private Limited (“<b>Company</b>”) values your privacy. In this Privacy Policy (“<b>Policy</b>”), we describe the information that we collect about you when you visit the website www.strongm8.com or use the StrongM8 app at app.strongm8.com (collectively the “<b>Website</b>”) and the coaching services offered on or through the Website, and how we use and disclose that information. For the purposes of the Digital Personal Data Protection Act, 2023 (“<b>DPDP Act</b>”), the Company is the Data Fiduciary for your personal data.")),
  ])

C("P2", "privacy", "Contact and Grievance Officer", "Which email address handles privacy questions and complaints?",
  "The policy uses support@strongm8.com, but the website and terms use admin@strongm8.com. Pick the one that’s actually monitored. Your choice is used everywhere a contact email appears in these changes. The section also gains the DPDP Act and the right to complain to the Data Protection Board.",
  options=[
    dict(key=e, label=e, edits=[
      dict(doc="privacy", op="replace", start="If you have any questions or comments about the Privacy Policy", html=P(
        f"If you have any questions or comments about the Privacy Policy, please contact us at {e}. This Policy is incorporated into and is subject to the Company’s “Terms of Use”, which can be accessed at the Website. Your use of the Website and any personal information you provide on the Website for registering for any services offered by the Company (“<b>Services</b>”) remains subject to the terms of the Policy, the Terms of Use and the Refund Policy (collectively the “<b>Agreement</b>”).")),
      dict(doc="privacy", op="replace", start="In terms of the Information Technology", html=P(
        f"In terms of the DPDP Act and the rules made under it, the Information Technology Act, 2000 and the Information Technology (Reasonable Security Practices and Procedures and Sensitive Personal Data or Information) Rules, 2011, any grievance or complaint about your personal data may be sent to Chirag Jain, Grievance Officer, at {e}. We will respond within 1 (one) month. If you are not satisfied with our response, you may complain to the Data Protection Board of India.")),
    ]) for e in ("admin@strongm8.com", "support@strongm8.com")
  ], recommend="admin@strongm8.com")

C("P3", "privacy", "A.1 What we collect", "List the data the app really collects",
  "The old list was generic. The app collects health questionnaires, blood reports, videos, photos, chat and call notes, and the policy should name them.",
  edits=[dict(doc="privacy", op="replace", start="· personal information collected at the time of your registration", end="· personal information and sensitive personal data", html=UL(
    "<b>Waitlist and account details:</b> your name, email address, WhatsApp number, goals, date of birth, sex, country, time zone and preferred currency.",
    "<b>Health information</b> (sensitive personal data): your answers to health and medical questionnaires, medical history, injuries, medications and restrictions, blood test and other medical reports you upload, body composition results, measurements and body weight.",
    "<b>Training and lifestyle information:</b> your workout and cardio logs, assessment results, weekly check-in answers, food and macro logs and any other information you enter in the app.",
    "<b>Photos and videos:</b> exercise technique videos you upload and, if you choose, progress photos.",
    "<b>Messages and calls:</b> your messages with your coach in the app, call bookings, and notes of video calls. Calls take place on Google Meet. Your coach may turn on Google Meet’s note-taking feature, which produces written notes of the call; you will be told when it is on, and you can ask for it to be turned off.",
    "<b>Payment information:</b> amounts, dates, currency, payment method type and Razorpay reference numbers. Your full card, bank or UPI details are collected and held by Razorpay, not by us.",
    "<b>Device information:</b> if you allow notifications, a notification address for your browser or device."))])

C("P4", "privacy", "A.2 and A.3 Usage data and cookies", "Remove advertising and tracking; say what cookies are actually used",
  "The old text described ad networks, Google ad cookies and ignoring “do not track”. Neither the new website nor the app uses advertising or analytics cookies.",
  edits=[dict(doc="privacy", op="replace", start="2. COLLECTION OF USAGE DATA", end="You can manage your cookie preferences", html=H("2. COOKIES AND TECHNICAL INFORMATION") + "\n" + P(
    "The website www.strongm8.com does not use advertising or analytics cookies. The StrongM8 app uses only essential cookies and browser storage, to keep you signed in, remember your settings and let the app work offline. Our hosting providers keep standard server logs (such as IP address, browser type, the pages requested and the time) to keep the service secure and working. We do not sell your information or use it for advertising.",
    "You can manage cookies through your browser settings, but the app cannot keep you signed in without its essential cookies.")),
    dict(doc="privacy", op="replace", start="4. COLLECTION OF PAYMENT INFORMATION", html=H("3. COLLECTION OF PAYMENT INFORMATION"))])

C("P5", "privacy", "B.1 How we use your information", "Specific purposes only; no marketing by default or unlisted uses",
  "The data-protection law requires stated purposes. The old list included promotional emails, demographic targeting and “new and unanticipated uses”. It also treated registration as consent to calls even for numbers on the Do Not Disturb register.",
  edits=[dict(doc="privacy", op="replace", start="We collect your personal information and aggregate information", end="From time to time, the Company may use personal information", html=P(
    "We use your personal information, with your consent, for the following purposes:") + "\n" + UL(
    "To assess whether training is safe and suitable for you, and to plan, deliver and review your coaching;",
    "To verify your identity and let you sign in and use the Website;",
    "To book and hold calls with you and keep notes of them;",
    "To process payments, subscriptions and refunds through our payment provider;",
    "To send you messages about your coaching, such as reminders, plan updates, payment notices and replies, by app notification, email or WhatsApp;",
    "For customer support and to respond to your enquiries;",
    "To keep records that the law requires, such as tax and accounting records;",
    "To keep the Website secure, fix problems and improve it; and",
    "To resolve disputes, enforce our Terms of Use and investigate or prevent fraud or illegal activity, or as otherwise required by law.") + "\n" + P(
    "We will not use your personal information for a new purpose without telling you and, where the law requires, asking for your consent. We send promotional messages only if you have agreed to receive them, and you can opt out at any time."))])

C("P6", "privacy", "New: B.2 AI tools", "Tell clients their data is processed by Claude (Anthropic) to help the coach",
  "The app sends logs, check-ins, test reports, chat messages and your notes to Claude to draft programmes, weekly notes and call prep. This is health data going to a US provider, so it must be disclosed.",
  edits=[dict(doc="privacy", op="insert_after", start="It is further clarified that your registration", html=H("2. USE OF ARTIFICIAL-INTELLIGENCE TOOLS") + "\n" + P(
    "To help your coach analyse your progress, read your test reports, prepare for calls and draft programmes and notes, we use Claude, an artificial-intelligence model provided by Anthropic, PBC (USA). The information sent may include your training and food logs, check-in answers, health and test information, messages with your coach and your coach’s notes. Anthropic processes it only to provide this service to us and, under its commercial terms, does not use it to train its models. Your coach reviews everything before it reaches you, and no decision about you is made by an automated tool alone."))])

C("P7", "privacy", "B.1 (old paragraph)", "Remove “registration is consent to promotional calls even on Do Not Disturb”",
  "Registering for a service can’t override the national Do Not Disturb register for promotional calls, and the clause conflicts with consent under the DPDP Act. Service messages are covered by P5.",
  edits=[dict(doc="privacy", op="delete", start="It is further clarified that your registration")])

C("P8", "privacy", "C. Newsletters, polls and surveys", "Replace with how we message you",
  "There is no newsletter, polling or survey system. Marketing opt-out is kept.",
  edits=[dict(doc="privacy", op="replace", start="C. Electronic Newsletters, Invitations, Polls and Surveys", end="We may use the information that we collect to send you marketing", html=H("C. Messages We Send You") + "\n" + P(
    "We send you messages about your coaching (for example reminders, plan updates, payment notices and replies from your coach) by app notification, email or WhatsApp. You can turn app notifications off in your device or browser settings. From time to time we may ask for feedback about the Services; answering is optional. We send promotional messages only with your consent, and every promotional email includes a way to unsubscribe."))])

C("P9", "privacy", "D. Security", "Describe the actual safeguards and promise breach notification",
  "The DPDP Act requires reasonable safeguards and telling affected people and the Data Protection Board about a breach.",
  edits=[dict(doc="privacy", op="replace", start="We implement industry-standard security measures", html=P(
    "We protect your personal information with reasonable security safeguards, including encrypted connections (HTTPS), encryption of stored data by our hosting providers, sign-in without passwords, and access controls that limit your information to you, your coach and the service providers listed below. Payments are processed by Razorpay; we never see or store your full card, bank or UPI details. No security measures, however, are 100% complete, and we cannot guarantee that your information will never be accessed by others. If a personal data breach affects you, we will tell you and the Data Protection Board of India as the law requires. Please be careful to avoid “phishing” scams, where someone may send you a message that looks like it is from the Company asking for your personal information."))])

C("P10", "privacy", "E.2 Service providers", "Name the providers who handle client data",
  "The old text was generic and mentioned survey partners. Clients should know who processes their health data and where.",
  edits=[dict(doc="privacy", op="replace", start="The Company may contract with various third parties for the provision", html=P(
    "We use the following service providers to run the Website and deliver the Services. They may only use your information to provide their services to us:") + "\n" + UL(
    "<b>Supabase</b>: database and file storage (your account, health, training data, photos and videos), stored in Singapore;",
    "<b>Vercel</b>: hosting of the Website and app;",
    "<b>Razorpay</b> (India): payments and subscriptions;",
    "<b>Google</b>: sign-in with Google, calendar bookings, Google Meet calls and call notes, and sign-in emails;",
    "<b>Anthropic</b> (USA): the Claude AI model described above;",
    "<b>Resend</b> (USA): notification emails;",
    "<b>Apple, Google and Mozilla</b> push services: delivering app notifications to your device; and",
    "<b>WhatsApp</b>: messages you choose to exchange with your coach there."))])

C("P11", "privacy", "New: E.6 Transfers outside India", "Say that data is stored in Singapore and some is processed in the USA",
  "Data stored or processed abroad must be disclosed. This also matters for clients outside India.",
  edits=[dict(doc="privacy", op="insert_after", start="The Company may share your personal information with other users", html=H("6. TRANSFERS OUTSIDE INDIA") + "\n" + P(
    "Your data is stored in Singapore, and some of our service providers process it in other countries, including the USA. We transfer personal data outside India only as permitted under the DPDP Act. If you live outside India, your information is transferred to and processed in India, Singapore and the USA to provide the Services."))])

C("P12", "privacy", "G. Updating, deleting and correcting", "List clients’ rights under the DPDP Act and how to use them",
  "The old text said clients can edit their data by “logging into the Website” and allowed broad retention at our “sole discretion”. The Act gives specific rights: access, correction, erasure, withdrawing consent and nominating someone.",
  edits=[dict(doc="privacy", op="replace", start="G. Updating, Deleting and Correcting", end="You can review, correct and delete your personal information", html=H("G. Your Rights") + "\n" + P(
    "You have the right to:") + "\n" + UL(
    "ask for a summary of the personal data we hold about you and how it is used, and who we have shared it with;",
    "ask us to correct, complete or update your personal data (you can also edit many details yourself in the app);",
    "ask us to erase your personal data, subject to records we must keep by law;",
    "withdraw your consent at any time. Withdrawal does not affect anything done before it, but we may not be able to continue coaching you without the information we need to do so safely;",
    "nominate another person to exercise these rights on your behalf in the event of your death or incapacity; and",
    "complain to our Grievance Officer and, if you are not satisfied, to the Data Protection Board of India.") + "\n" + P(
    "To use any of these rights, message your coach in the app or email {EMAIL}. We will respond within 1 (one) month."))])

C("P13", "privacy", "H. Your choices", "Promotional messages are opt-in",
  "This now matches P5 and P8.",
  edits=[dict(doc="privacy", op="replace", start="The Company may send periodic promotional or informational emails", html=P(
    "We send promotional messages only if you have agreed to receive them. You can opt out at any time by following the instructions in the message or by contacting us; it may take up to 10 (ten) business days to process your request. You will still receive messages about your coaching, your account and your payments while you are a client."))])

C("P14", "privacy", "I. Data retention", "How long data is kept after a client leaves",
  "The old text said data is kept “for such period as required by law” and that you may keep contacting former clients. The Act requires deleting data once it’s no longer needed. Tax and accounting records must be kept for 8 years.",
  options=[
    dict(key=k, label=lbl, edits=[dict(doc="privacy", op="replace", start="All data pertaining to you including personal data", end="On your ceasing to be a registered user", html=P(
      "We keep your personal data while you are a client.",
      f"After your last subscription ends, we keep your coaching, health and training data for {per} in case you return, and then delete it. You can ask us to delete it sooner. Payment and invoice records are kept for 8 (eight) years, as tax and company law requires. Where we must keep information to resolve a dispute or comply with the law, we keep only what is needed, for as long as it is needed."))])
    for k, lbl, per in (("1y", "Delete 1 year after a client leaves", "1 (one) year"), ("3y", "Delete 3 years after a client leaves", "3 (three) years"))
  ], recommend="1y")

C("P15", "privacy", "J. Third-party ad networks", "Remove the advertising section",
  "There are no ad networks on the website or in the app.",
  edits=[dict(doc="privacy", op="delete", start="J. Third-Party Ad Networks", end="We participate in third party ad networks")])

C("P16", "privacy", "K. Your full name and account protection", "Sign-in without passwords",
  "The app has no passwords. Access is through Google or an email code.",
  edits=[dict(doc="privacy", op="replace", start="Your password is the key to your registered account", html=P(
    "You sign in with your Google account or with a one-time code or link sent to your email, so access to that email account or Google account is the key to your StrongM8 account. Keep them secure and do not share sign-in codes with anyone. If you think someone else has accessed your account, tell us immediately."))])

C("P17", "privacy", "L. User generated content", "What you share stays between you and your coach",
  "The old text said everything you post is visible to all visitors, which was about a public forum. In the app, only you and your coach see it.",
  edits=[dict(doc="privacy", op="replace", start="The Company invites you to post content on the Website", html=P(
    "The messages, videos, photos, logs and other information you share in the app are visible only to you and your coach (and processed by the service providers listed above). We do not show them publicly or use them in marketing without your separate written consent."))])

C("P18", "privacy", "New: Children", "Children’s data (matches your choice in T5)",
  "Required if you accept anyone under 18. With 18+ only, the policy says so.",
  options=[
    dict(key="adults", label="18 and over only", edits=[dict(doc="privacy", op="insert_after", start="THIS POLICY IS CURRENT AS OF THE EFFECTIVE DATE", html=H("N. Children") + "\n" + P(
      "The Services are only for people aged 18 and over. We do not knowingly collect personal data of anyone under 18; if we learn that we have, we will delete it."))]),
    dict(key="guardian", label="Under 18 allowed with a parent or guardian", edits=[dict(doc="privacy", op="insert_after", start="THIS POLICY IS CURRENT AS OF THE EFFECTIVE DATE", html=H("N. Children") + "\n" + P(
      "We process the personal data of anyone under 18 only with the verifiable consent of their parent or legal guardian, only to provide the Services, and never for tracking, behavioural monitoring or advertising."))]),
  ])

C("P19", "privacy", "M. Policy updates", "Tell clients about big changes and ask them to agree again",
  "Matches T4 and what the app does. Also takes it out of all capitals.",
  edits=[dict(doc="privacy", op="replace", start="THIS POLICY IS CURRENT AS OF THE EFFECTIVE DATE", html=P(
    "This Policy is current as of the date set out above. We may change it from time to time and will post the updated Policy on the Website. If we make a material change, we will tell you in the StrongM8 app and ask you to agree to the updated Policy before you continue using the Services."))])

# ---------------------------------------------------------------- REFUND POLICY
C("R1", "refunds", "Weekly subscription", "Remove the 12-week plan",
  "You no longer sell 12-week plans.",
  edits=[
    dict(doc="refunds", op="delete", start="Cancellations will be considered only for"),
    dict(doc="refunds", op="delete", start="Customers will not be entitled to any refunds or returns on cancelling"),
  ])

C("R2", "refunds", "Weekly subscription", "How to cancel, and when it takes effect",
  "Keeps the same rule (no refund for weeks already paid) and adds how to cancel.",
  edits=[dict(doc="refunds", op="replace", start="Customers can cancel “Weekly Subscription” plans", html=
    "<li>You can cancel your weekly subscription at any time by messaging your coach in the StrongM8 app or emailing {EMAIL}. If you pay by UPI Autopay, you can also cancel the mandate from your UPI app. You will not be charged after cancellation, but weeks that have already been paid for are not refunded.</li>")])

C("R3", "refunds", "Onboarding fee", "Replace consultation calls with a rule for the onboarding fee",
  "You don’t sell separate consultation calls any more, but the onboarding fee has no refund rule. Pick one.",
  options=[
    dict(key="before-call", label="Full refund if cancelled before the onboarding call", edits=[dict(doc="refunds", op="replace", start="Cancellations for “Consultation Calls”", html=
      "<li>The onboarding fee is refunded in full if you cancel before your onboarding call. Once the onboarding call has taken place, the onboarding fee is not refundable.</li>")]),
    dict(key="none", label="Onboarding fee not refundable", edits=[dict(doc="refunds", op="replace", start="Cancellations for “Consultation Calls”", html=
      "<li>The onboarding fee is not refundable once paid.</li>")]),
  ], recommend="before-call")

C("R4", "refunds", "Calls", "Missed or rescheduled calls",
  "The policy is silent on this today.",
  edits=[dict(doc="refunds", op="insert_after", start="Cancellations for “Consultation Calls”", html=
    "<li>You can reschedule a call in the app. Calls that are missed without rescheduling are not refunded or made up.</li>")])

C("R5", "refunds", "Refund processing", "Refund timing, wrong charges and how to ask",
  "“3-5 Days days” was a typo and shorter than banks usually take (5–7 working days through Razorpay). Duplicate or mistaken charges weren’t covered.",
  edits=[dict(doc="refunds", op="replace", start="raw:</ul>", end="In case of any Refunds", html=
    "<li>If you are charged twice or charged by mistake, the extra amount is refunded in full once confirmed.</li>\n</ul>\n<p>To ask for a refund, message your coach in the StrongM8 app or email {EMAIL}. Approved refunds are made to the original payment method through Razorpay; your bank or payment provider usually takes 5–7 working days to show them.</p>\n<p>This Refund and Returns Policy was last updated on {DATE}.</p>")])
