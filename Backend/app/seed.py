from sqlalchemy.orm import Session
from .models import Article, Booking, Lawyer, Profile, Review


def seed_database(db: Session) -> None:
    if db.query(Lawyer).count() == 0:
        db.add_all([
            Lawyer(
                name="Adv. Karthikeyan S.",
                specialization="Property & Real Estate",
                district="Tiruchirappalli",
                court="Trichy District Court",
                experience=14,
                rating=4.9,
                fee=1000,
                languages="Tamil, English",
                bio="Specializes in land title verification, boundary disputes, patta/chitta records, and property registration.",
                image="images/lawyer-1.jpg",
            ),
            Lawyer(
                name="Adv. Priya Dharshini",
                specialization="Family Law",
                district="Tiruchirappalli",
                court="Family Court, Trichy",
                experience=9,
                rating=4.8,
                fee=800,
                languages="Tamil, English",
                bio="Handles divorce mediation, custody, maintenance, and domestic legal protection.",
                image="images/lawyer-2.jpg",
            ),
            Lawyer(
                name="Adv. Vigneshwaran R.",
                specialization="Criminal Law",
                district="Chennai",
                court="Madras High Court",
                experience=16,
                rating=4.9,
                fee=1500,
                languages="Tamil, English",
                bio="Senior criminal defense counsel practicing in bail applications, FIR matters, and trials.",
                image="images/lawyer-3.jpg",
            ),
            Lawyer(
                name="Adv. Ananya Krishnan",
                specialization="Cyber Law",
                district="Chennai",
                court="Egmore Magistrate Court",
                experience=7,
                rating=4.7,
                fee=1200,
                languages="English, Tamil",
                bio="Focuses on online banking/UPI fraud, cyber defamation, data privacy, and IT Act complaints.",
                image="images/lawyer-4.jpg",
            ),
            Lawyer(
                name="Adv. Senthil Kumar M.",
                specialization="Civil Law",
                district="Coimbatore",
                court="Coimbatore District Court",
                experience=12,
                rating=4.8,
                fee=900,
                languages="Tamil, English",
                bio="Experienced in contract disputes, recovery suits, consumer claims, and injunctions.",
                image="images/lawyer-5.jpg",
            ),
            Lawyer(
                name="Adv. Meenakshi Sundaram",
                specialization="Corporate Law",
                district="Madurai",
                court="Madurai Bench (HC)",
                experience=11,
                rating=4.9,
                fee=1400,
                languages="Tamil, English",
                bio="Advises startups and SMEs on incorporation, agreements, compliance, and arbitration.",
                image="images/lawyer-6.jpg",
            ),
        ])

    if db.query(Booking).count() == 0:
        db.add_all([
            Booking(
                lawyer_id=1,
                lawyer_name="Adv. Karthikeyan S.",
                specialization="Property & Real Estate",
                district="Tiruchirappalli",
                date="2026-12-22",
                mode="Video Call",
                fee=1000,
                status="Confirmed",
                notes="Need title verification for family plot.",
            ),
            Booking(
                lawyer_id=2,
                lawyer_name="Adv. Priya Dharshini",
                specialization="Family Law",
                district="Tiruchirappalli",
                date="2026-12-10",
                mode="In-Person",
                fee=800,
                status="Completed",
                notes="Initial consultation.",
            ),
        ])

    if db.query(Review).count() == 0:
        db.add(
            Review(
                lawyer_name="Adv. Priya Dharshini",
                rating=5,
                date="2026-12-11",
                comment="Clear guidance and practical next steps.",
            )
        )

    if db.query(Profile).count() == 0:
        db.add(
            Profile(
                full_name="Arun Kumar",
                email="arun.kumar@example.com",
                phone="+91 98765 43210",
                district="Tiruchirappalli",
                address="Thillai Nagar, Tiruchirappalli",
            )
        )

    if db.query(Article).count() == 0:
        db.add_all([
            Article(
                category="Property Rights",
                title="Checking Patta, Chitta & Encumbrance Certificate",
                summary="Verify ownership history and encumbrances before executing any land agreement or sale deed.",
            ),
            Article(
                category="Cyber Safety",
                title="Immediate Steps After Online UPI or Bank Fraud",
                summary="Report promptly via official cybercrime channels and preserve transaction IDs and statements.",
            ),
            Article(
                category="Consumer Rights",
                title="Filing Consumer Grievances for Defective Goods or Services",
                summary="Keep invoices, warranties, and written complaints ready when approaching a consumer commission.",
            ),
            Article(
                category="Family Law",
                title="Preparing for a Family Mediation Session",
                summary="Organize certificates, timelines, and proposed terms before meeting counsel.",
            ),
        ])

    db.commit()