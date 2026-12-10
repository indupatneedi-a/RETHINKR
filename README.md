# ♻️ RETHINKR

**Transforming Plastic Waste into an Identifiable, Valuable and Reusable Resource.**

Built by **Team TechZy** for **Innovision AP 2026**
Theme: Smart Governance, Cities & Infrastructure | Problem Area: Waste Management and Recycling

> **Project status:** RETHINKR is at the initial stage of development. The technologies and features described below are our planned design. Integrations such as IBM watsonx.ai and IBM Bob have not yet been implemented.

---

## 🌍 The Problem

Households and small businesses can't easily identify, value or sell their plastic waste, and recyclable plastic ends up dumped or in water bodies.

Plastic pollution affects cities, rivers (including the Ganga), oceans and ecosystems. Without knowing how to segregate plastic, which types are recyclable, what it is worth or who will buy it, recyclable plastic gets mixed with general waste, dumped, or eventually enters water bodies. This means polluted water bodies, harm to wildlife, lost recyclable resources and lost income for households, collectors and small businesses.

## 💡 Our Solution

RETHINKR is an AI-powered plastic waste management platform. It combines AI plastic identification, value estimation, an offer-based buyer marketplace and a QR-based Plastic Impact Passport that traces each batch from collection to recycling.

### Six core features

| # | Feature | What it does |
|---|---------|--------------|
| 1 | **AI Plastic Scanner** | Users upload or capture a photo; AI identifies the probable plastic category (PET, HDPE, PP) |
| 2 | **Plastic Quality and Value Estimator** | Assesses visible condition and estimates approximate value from type, quality, weight and market rates |
| 3 | **Circular Product Recommendations** | Suggests recycling, reuse and upcycling options and potential products |
| 4 | **Smart Buyer Marketplace** | Connects households, shops and collectors with buyers and recyclers; buyers submit offers on listings |
| 5 | **Smart Collection and Logistics** | Helps coordinate collection and delivery between users, collectors and buyers |
| 6 | **QR-based Plastic Impact Passport** | Gives each plastic batch a unique QR-based digital identity to track collection, delivery and recycling |

## 🔄 How It Works

1. **Register** as a household, shop, waste collector, recycler or buyer
2. **Scan** a photo of the plastic waste; AI identifies the probable plastic type
3. **Estimate value:** the user enters the weight manually; the platform assesses visible quality and estimates approximate value
4. **Get recommendations** for recycling, reuse and upcycling
5. **List** the plastic on the marketplace
6. **Receive offers** from registered buyers and recyclers
7. **Collection and delivery** are coordinated by buyers or registered collectors
8. **QR tracking** follows the batch through collection, delivery and recycling
9. **Impact dashboard** shows quantity contributed, earnings and recycling outcomes; a batch is marked processed only after recycler confirmation

## 🏗️ Planned Architecture

```mermaid
flowchart LR
    U[Users] --> F[React.js Website]
    F --> B[Python FastAPI Backend]
    B --> AI[AI Analysis]
    B --> DB[(Supabase Database)]
    AI --> M[Buyer Marketplace]
    DB --> M
    AI --> Q[QR-based Tracking]
    DB --> Q
```

| Layer | Technology | Role |
|-------|-----------|------|
| Frontend | React.js | Responsive, mobile-friendly website: register, upload images, create listings, view offers, track batches |
| Backend | Python, FastAPI | Application logic, image processing, AI integration, marketplace operations |
| Database | Supabase | Users, listings, buyer offers, transactions and tracking records |
| AI | Google Gemini API | Identifies probable plastic categories from photos |
| AI | Python-based image analysis | Supports identification and preliminary quality assessment |
| AI (planned) | IBM watsonx.ai | Circular product recommendations |
| QR codes | Python QR Code library | Unique QR code for each plastic batch |
| Hosting (planned) | Netlify (frontend), Render (backend) | Deployment |
| Development (planned) | IBM Bob | AI coding assistant for building the project |

## 👥 Target Users

Households, shops and small businesses, waste collectors, recyclers, buyers and small entrepreneurs, Self-Help Groups (SHGs), and government authorities and municipal bodies.

## 📶 Support for Poor Internet Connectivity

- Mobile-first, low-bandwidth website design
- Lightweight interface and compressed images
- Save listing details locally and upload later
- Future support for Progressive Web App (PWA) and offline data synchronisation

Live buyer offers, AI image analysis and transaction updates require an internet connection.

## 🌱 Expected Impact

- **Environmental:** reduce plastic pollution, improve recycling awareness, recover recyclable resources and support responsible disposal
- **Economic:** extra income for households, waste collectors, small businesses, SHGs and recyclers
- **Long-term:** a sustainable circular economy where plastic waste creates economic opportunity

## 🔭 Future Vision (3–5 Years)

- Expand across cities and rural communities
- Improve AI identification accuracy
- Build a network of verified recyclers, scrap dealers, manufacturers and SHGs
- Introduce regional languages and voice-based assistance
- Strengthen QR-based traceability
- Explore collaborations with municipal bodies

## 👨‍👩‍👧‍👦 Team TechZy

B.Tech CSE (AI & ML), 1st Year, PYDAH COLLEGE OF ENGINEERING

- Indu Seetala Patneedi (Team Leader)
- Saranya Gandu
- Kudupudi Venkata Mahalakshmi
- Kuppala Tejeswari

## 🚀 Getting Started

Setup and run instructions will be added as development progresses.

---

*Our ultimate vision: a platform where every recyclable piece of plastic can be identified, valued, recovered and given a new purpose.*.
