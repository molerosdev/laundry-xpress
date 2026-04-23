PRODUCT REQUIREMENTS DOCUMENT (PRD)
Product Name: Laundry Xpress
1. 🎯 Product Vision

Laundry Xpress is a two-sided marketplace that connects:

Customers who need laundry pickup & delivery
Verified service providers who handle the logistics

The platform facilitates:

Job matching
Pricing calculation
Secure payments (Stripe escrow)
Quality assurance (photo verification + insurance)
2. 👥 User Roles
A. Customer
Request laundry service
Input pounds of clothes
Track job status
Pay via app
Rate provider
B. Service Provider
Apply + pass background check
Pay onboarding ($10) + optional $10/month insurance
Accept jobs
Pick up → wash → deliver
Upload proof photos
Receive payment
C. Admin (You)
Approve providers
Monitor all jobs
Manage pricing rules
Handle disputes
Control platform fees
View analytics
3. 🔁 Core User Flow
Customer Flow
Create account
Enter request:
Address
Pounds of clothes
See estimated price
Submit request
Provider accepts
Track status:
Accepted
Picked up
In progress
Delivered
Pay (held in escrow)
Confirm delivery (auto-release funds)
Provider Flow
Register + pay $10 onboarding
Background check verification
Accept job
Schedule pickup
Pick up clothes (upload photo)
Wash (home or laundromat)
Deliver (upload photo)
Payment released
4. 💰 Pricing & Monetization Logic
Dynamic Pricing Formula (initial version)
Total Price = 
(Base Price per lb * Pounds)
+ Distance Cost
+ Time Factor
+ Service Fee (10%)
Example:
50 lbs × $1.50 = $75
Distance = $20
Time factor = $10
Total = $105
App takes 10% = $10.50
Revenue Streams
10% per transaction
$10 onboarding fee (providers)
$10/month insurance subscription (providers)
5. 🔐 Payments (Stripe Integration)
Customer pays upfront
Funds held in escrow (Stripe Connect)
Released after delivery confirmation
Platform automatically deducts 10%
6. 🛡️ Trust & Safety
Required:
Background check (3rd party API)
Identity verification
Photo proof:
Pickup photo
Delivery photo
Insurance Model:
Optional $10/month
Covers lost/damaged clothes
Admin-controlled claims process
7. 📸 Media Storage
Use AWS S3
Store:
Pickup photos
Delivery photos
Linked to job ID
8. 🏗️ Tech Architecture
Backend
Django + Django REST Framework
Auth: JWT
Payments: Stripe Connect
Mobile
Flutter (iOS + Android single codebase)
Web App
Django + React (or Django templates for MVP)
Hosting
Amazon Web Services
EC2 (backend)
S3 (images)
RDS (PostgreSQL)
CloudFront (CDN)
9. 🧱 Core Features
MUST HAVE (MVP)
User authentication
Job request system
Provider matching
Stripe payments
Status tracking
Photo upload
Admin dashboard
🚀

   