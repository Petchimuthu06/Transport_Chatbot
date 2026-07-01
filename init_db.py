from app import app, db, FAQ

# -----------------------------
# All FAQs
# -----------------------------

faq_data = [

# ===============================
# TRUCK - BOOKING
# ===============================

("Truck","Booking","How do I book a truck?","You can book a truck by contacting our office or using our website."),
("Truck","Booking","What documents are required for booking?","Valid ID proof and shipment details are required."),
("Truck","Booking","Can I book a truck online?","Yes, online booking is available."),
("Truck","Booking","How much is the booking charge?","Booking charges depend on distance and load."),
("Truck","Booking","Can I schedule a truck in advance?","Yes, advance booking is available."),

# ===============================
# TRUCK - CANCELLATION
# ===============================

("Truck","Cancellation","How can I cancel my booking?","You can cancel by contacting customer care."),
("Truck","Cancellation","Is cancellation free?","Cancellation charges may apply."),
("Truck","Cancellation","Will I get a refund?","Refund depends on cancellation policy."),
("Truck","Cancellation","How long does refund take?","Refund will be processed within 5-7 working days."),
("Truck","Cancellation","Can I cancel after dispatch?","No, cancellation is not allowed after dispatch."),

# ===============================
# TRUCK - RESCHEDULE
# ===============================

("Truck","Reschedule","Can I reschedule my booking?","Yes, before dispatch."),
("Truck","Reschedule","Is there any rescheduling fee?","No fee if requested 24 hours before."),
("Truck","Reschedule","How do I reschedule?","Contact customer support."),
("Truck","Reschedule","Can I change delivery date?","Yes, subject to vehicle availability."),
("Truck","Reschedule","Can I change pickup location?","Yes, additional charges may apply."),

# ===============================
# BUS - BOOKING
# ===============================

("Bus","Booking","How do I book a bus?","Visit our office or call customer support."),
("Bus","Booking","Can I reserve seats?","Yes, seat reservation is available."),
("Bus","Booking","Can I pay online?","Yes, online payment is supported."),
("Bus","Booking","Do I receive a booking confirmation?","Yes, via SMS or email."),
("Bus","Booking","Can I book for a group?","Yes, group bookings are accepted."),

# ===============================
# BUS - CANCELLATION
# ===============================

("Bus","Cancellation","Can I cancel my bus booking?","Yes, before departure."),
("Bus","Cancellation","What is the cancellation policy?","Charges depend on cancellation time."),
("Bus","Cancellation","How do I request a refund?","Refund can be requested through customer care."),
("Bus","Cancellation","Will full amount be refunded?","Refund depends on policy."),
("Bus","Cancellation","Can I cancel on travel day?","Only before departure time."),

# ===============================
# BUS - RESCHEDULE
# ===============================

("Bus","Reschedule","Can I change travel date?","Yes, depending on seat availability."),
("Bus","Reschedule","Can I change destination?","Yes, extra fare may apply."),
("Bus","Reschedule","How do I reschedule bus ticket?","Contact support."),
("Bus","Reschedule","Can I change passenger name?","No."),
("Bus","Reschedule","Can I postpone my trip?","Yes, before departure."),

# ===============================
# LORRY - BOOKING
# ===============================

("Lorry","Booking","How do I hire a lorry?","Contact our booking office."),
("Lorry","Booking","Can I transport heavy goods?","Yes."),
("Lorry","Booking","What are the charges?","Charges depend on load and distance."),
("Lorry","Booking","Can I book immediately?","Yes, subject to availability."),
("Lorry","Booking","Do you provide drivers?","Yes."),

# ===============================
# LORRY - CANCELLATION
# ===============================

("Lorry","Cancellation","Can I cancel a lorry booking?","Yes."),
("Lorry","Cancellation","Will cancellation charges apply?","Yes, according to policy."),
("Lorry","Cancellation","How can I request cancellation?","Call customer care."),
("Lorry","Cancellation","Will advance payment be refunded?","Depends on timing."),
("Lorry","Cancellation","Can I cancel after loading?","No."),

# ===============================
# LORRY - RESCHEDULE
# ===============================

("Lorry","Reschedule","Can I reschedule lorry booking?","Yes."),
("Lorry","Reschedule","Can I change loading date?","Yes."),
("Lorry","Reschedule","Can I change unloading location?","Yes."),
("Lorry","Reschedule","Will additional charges apply?","Sometimes."),
("Lorry","Reschedule","How to request rescheduling?","Contact support."),

# ===============================
# MINI VAN - BOOKING
# ===============================

("Mini Van","Booking","How do I book a mini van?","Call customer care."),
("Mini Van","Booking","Can I book for family travel?","Yes."),
("Mini Van","Booking","Can I hire with driver?","Yes."),
("Mini Van","Booking","Do you provide AC vans?","Yes."),
("Mini Van","Booking","Can I book hourly?","Yes."),

# ===============================
# MINI VAN - CANCELLATION
# ===============================

("Mini Van","Cancellation","Can I cancel my mini van booking?","Yes."),
("Mini Van","Cancellation","How do I cancel?","Call customer support."),
("Mini Van","Cancellation","Will I receive refund?","As per policy."),
("Mini Van","Cancellation","Can I cancel after driver allocation?","No."),
("Mini Van","Cancellation","How long for refund?","Within 7 days."),

# ===============================
# MINI VAN - RESCHEDULE
# ===============================

("Mini Van","Reschedule","Can I change pickup time?","Yes."),
("Mini Van","Reschedule","Can I change destination?","Yes."),
("Mini Van","Reschedule","Can I postpone booking?","Yes."),
("Mini Van","Reschedule","Can I change vehicle type?","Subject to availability."),
("Mini Van","Reschedule","How do I reschedule?","Contact customer support.")

]

# -----------------------------
# Insert Data
# -----------------------------

with app.app_context():

    db.create_all()

    if FAQ.query.count() == 0:

        for vehicle, category, question, answer in faq_data:

            faq = FAQ(
                vehicle=vehicle,
                category=category,
                question=question,
                answer=answer
            )

            db.session.add(faq)

        db.session.commit()

        print("✅ FAQs inserted successfully!")

    else:
        print("⚠ Database already contains FAQs.")