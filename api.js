/**
 * LawConnect Backend API Contract (LocalStorage Mock Mode)
 * Replace methods inside API with fetch() calls when the backend is connected.
 */

const DEFAULT_LAWYERS = [
    {
      id: 1,
      name: "Adv. Karthikeyan S.",
      specialization: "Property & Real Estate",
      district: "Tiruchirappalli",
      court: "Trichy District Court",
      experience: 14,
      rating: 4.9,
      fee: 1000,
      languages: "Tamil, English",
      bio: "Specializes in land title verification, boundary disputes, patta/chitta records, and property registration.",
      image: "images/lawyer-1.jpg"
    },
    {
      id: 2,
      name: "Adv. Priya Dharshini",
      specialization: "Family Law",
      district: "Tiruchirappalli",
      court: "Family Court, Trichy",
      experience: 9,
      rating: 4.8,
      fee: 800,
      languages: "Tamil, English",
      bio: "Handles divorce mediation, custody, maintenance, and domestic legal protection.",
      image: "images/lawyer-2.jpg"
    },
    {
      id: 3,
      name: "Adv. Vigneshwaran R.",
      specialization: "Criminal Law",
      district: "Chennai",
      court: "Madras High Court",
      experience: 16,
      rating: 4.9,
      fee: 1500,
      languages: "Tamil, English",
      bio: "Senior criminal defense counsel practicing in bail applications, FIR matters, and trials.",
      image: "images/lawyer-3.jpg"
    },
    {
      id: 4,
      name: "Adv. Ananya Krishnan",
      specialization: "Cyber Law",
      district: "Chennai",
      court: "Egmore Magistrate Court",
      experience: 7,
      rating: 4.7,
      fee: 1200,
      languages: "English, Tamil",
      bio: "Focuses on online banking/UPI fraud, cyber defamation, data privacy, and IT Act complaints.",
      image: "images/lawyer-4.jpg"
    },
    {
      id: 5,
      name: "Adv. Senthil Kumar M.",
      specialization: "Civil Law",
      district: "Coimbatore",
      court: "Coimbatore District Court",
      experience: 12,
      rating: 4.8,
      fee: 900,
      languages: "Tamil, English",
      bio: "Experienced in contract disputes, recovery suits, consumer claims, and injunctions.",
      image: "images/lawyer-5.jpg"
    },
    {
      id: 6,
      name: "Adv. Meenakshi Sundaram",
      specialization: "Corporate Law",
      district: "Madurai",
      court: "Madurai Bench (HC)",
      experience: 11,
      rating: 4.9,
      fee: 1400,
      languages: "Tamil, English",
      bio: "Advises startups and SMEs on incorporation, agreements, compliance, and arbitration.",
      image: "images/lawyer-6.jpg"
    }
  ];
  
  const DEFAULT_BOOKINGS = [
    {
      id: 101,
      lawyerId: 1,
      lawyerName: "Adv. Karthikeyan S.",
      specialization: "Property & Real Estate",
      district: "Tiruchirappalli",
      date: "2026-12-22",
      mode: "Video Call",
      fee: 1000,
      status: "Confirmed",
      notes: "Need title verification for family plot."
    },
    {
      id: 102,
      lawyerId: 2,
      lawyerName: "Adv. Priya Dharshini",
      specialization: "Family Law",
      district: "Tiruchirappalli",
      date: "2026-12-10",
      mode: "In-Person",
      fee: 800,
      status: "Completed",
      notes: "Initial consultation."
    }
  ];
  
  const DEFAULT_REVIEWS = [
    {
      id: 201,
      lawyerName: "Adv. Priya Dharshini",
      rating: 5,
      date: "2026-12-11",
      comment: "Clear guidance and practical next steps."
    }
  ];
  
  const DEFAULT_PROFILE = {
    fullName: "Arun Kumar",
    email: "arun.kumar@example.com",
    phone: "+91 98765 43210",
    district: "Tiruchirappalli",
    address: "Thillai Nagar, Tiruchirappalli"
  };
  
  const ARTICLES = [
    {
      id: 1,
      category: "Property Rights",
      title: "Checking Patta, Chitta & Encumbrance Certificate",
      summary: "Verify ownership history and encumbrances before executing any land agreement or sale deed."
    },
    {
      id: 2,
      category: "Cyber Safety",
      title: "Immediate Steps After Online UPI or Bank Fraud",
      summary: "Report promptly via official cybercrime channels and preserve transaction IDs, SMS alerts, and bank statements."
    },
    {
      id: 3,
      category: "Consumer Rights",
      title: "Filing Consumer Grievances for Defective Goods or Services",
      summary: "Keep invoices, warranties, and written complaints ready when approaching a consumer commission."
    },
    {
      id: 4,
      category: "Family Law",
      title: "Preparing for a Family Mediation Session",
      summary: "Organize marriage/birth certificates, timelines, and proposed terms before meeting counsel."
    }
  ];
  
  function readStore(key, fallback) {
    const raw = localStorage.getItem(key);
    if (!raw) {
      localStorage.setItem(key, JSON.stringify(fallback));
      return fallback;
    }
    return JSON.parse(raw);
  }
  
  const API = {
    async getLawyers(filters = {}) {
      let list = [...DEFAULT_LAWYERS];
      if (filters.district && filters.district !== "All") {
        list = list.filter((l) => l.district === filters.district);
      }
      if (filters.specialization && filters.specialization !== "All") {
        list = list.filter((l) => l.specialization === filters.specialization);
      }
      if (filters.query) {
        const q = filters.query.toLowerCase();
        list = list.filter((l) =>
          l.name.toLowerCase().includes(q) ||
          l.specialization.toLowerCase().includes(q) ||
          l.district.toLowerCase().includes(q) ||
          l.court.toLowerCase().includes(q)
        );
      }
      return list;
    },
  
    async getLawyerById(id) {
      return DEFAULT_LAWYERS.find((l) => l.id === Number(id)) || DEFAULT_LAWYERS[0];
    },
  
    async getBookings() {
      return readStore("lc_bookings", DEFAULT_BOOKINGS);
    },
  
    async createBooking(booking) {
      const bookings = readStore("lc_bookings", DEFAULT_BOOKINGS);
      const created = { id: Date.now(), status: "Confirmed", ...booking };
      bookings.unshift(created);
      localStorage.setItem("lc_bookings", JSON.stringify(bookings));
      return created;
    },
  
    async cancelBooking(id) {
      const bookings = readStore("lc_bookings", DEFAULT_BOOKINGS).map((b) =>
        b.id === Number(id) ? { ...b, status: "Cancelled" } : b
      );
      localStorage.setItem("lc_bookings", JSON.stringify(bookings));
      return bookings;
    },
  
    async getReviews() {
      return readStore("lc_reviews", DEFAULT_REVIEWS);
    },
  
    async addReview(review) {
      const reviews = readStore("lc_reviews", DEFAULT_REVIEWS);
      const created = {
        id: Date.now(),
        date: new Date().toISOString().split("T")[0],
        ...review
      };
      reviews.unshift(created);
      localStorage.setItem("lc_reviews", JSON.stringify(reviews));
      return created;
    },
  
    async getProfile() {
      return readStore("lc_profile", DEFAULT_PROFILE);
    },
  
    async updateProfile(profile) {
      localStorage.setItem("lc_profile", JSON.stringify(profile));
      return profile;
    },
  
    async getArticles() {
      return ARTICLES;
    },
  
    async analyzeIssue(text) {
      const lower = text.toLowerCase();
      let category = "Civil Law";
      if (/(land|property|plot|patta|rent|tenant|house|deed)/.test(lower)) category = "Property & Real Estate";
      else if (/(divorce|marriage|custody|family|alimony)/.test(lower)) category = "Family Law";
      else if (/(bail|fir|police|theft|assault|criminal|cheat)/.test(lower)) category = "Criminal Law";
      else if (/(cyber|online|upi|scam|fraud|hack|phishing)/.test(lower)) category = "Cyber Law";
      else if (/(company|startup|business|gst|contract|corporate)/.test(lower)) category = "Corporate Law";
  
      let district = "All";
      if (/(trichy|tiruchirappalli)/.test(lower)) district = "Tiruchirappalli";
      else if (/chennai/.test(lower)) district = "Chennai";
      else if (/coimbatore/.test(lower)) district = "Coimbatore";
      else if (/madurai/.test(lower)) district = "Madurai";
  
      const matches = await this.getLawyers({ specialization: category, district });
      return {
        category,
        district: district === "All" ? "All Districts" : district,
        advice: `This looks like a <strong>${category}</strong> matter. Gather relevant IDs, agreements, notices, or screenshots before your consultation.`,
        matches
      };
    }
  };
  