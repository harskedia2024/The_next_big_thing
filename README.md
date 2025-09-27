# CelebratePro - Effort Matters

A personalized celebration planning platform that helps busy people create memorable experiences for their loved ones. Built with Django + React.

## 🎯 Features

- **Bumble-style Wizard**: One-question-at-a-time plan creation
- **Event Management**: Weddings, birthdays, corporate events
- **DIY Catalog**: Curated gift ideas and experiences
- **User Dashboard**: Track your plans and interests
- **Email Notifications**: Beautiful HTML emails for all interactions
- **Admin Panel**: Manage briefs, leads, and users

## 🚀 Quick Start

### Backend (Django)
```bash
cd backend
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### Frontend (React)
```bash
cd frontend
npm install
npm run dev
```

### Using Batch File (Windows)
```bash
# Start React dev server
start-react.bat
```

## 📱 Live URLs

- **Django Backend**: http://localhost:8000/
- **React Frontend**: http://localhost:5173/
- **Admin Panel**: http://localhost:8000/admin/ (admin / Admin@123)

## 🎨 Pages & Features

### Django Templates
- **Home**: Landing page with call-to-action
- **Wizard**: `/wizard/0/` - Bumble-style step-by-step planning
- **Start Plan**: `/start-plan/` - Full form planning
- **Event Quote**: `/event-lead/` - Wedding/corporate inquiries
- **Catalog**: `/catalog/` - DIY gifts and experiences
- **Pricing**: `/pricing/` - Transparent pricing
- **Contact**: `/contact/` - Get in touch
- **Dashboard**: `/dashboard/` - User's plans and interests

### React App
- Modern UI with Tailwind CSS
- Router setup for future pages
- API integration ready

## 💰 Pricing

- **First Plan**: Free per account
- **Plan Only**: ₹200 (Elite), ₹350 (Premium)
- **Plan + Arrange**: Custom pricing after consultation

## 🛠 Tech Stack

### Backend
- Django 4.2 + Django REST Framework
- SQLite (dev) / PostgreSQL (production)
- Email notifications with HTML templates
- CORS enabled for React integration

### Frontend
- React 18 + TypeScript
- Vite for fast development
- Tailwind CSS for styling
- React Router for navigation
- Framer Motion for animations
- Axios for API calls

## 📧 Email Features

- **User Notifications**: Beautiful HTML emails when plans are submitted
- **Admin Alerts**: Rich notifications for new briefs and leads
- **Console Backend**: Emails print to console in development

## 🗄 Database Models

- **User**: Authentication and profiles
- **Brief**: Plan requests with preferences
- **EventLead**: Wedding/corporate inquiries
- **DIYItem**: Catalog items
- **DIYInterest**: User interest submissions
- **Address**: User addresses
- **Country**: Supported countries

## 🚀 Deployment

### Backend (Django)
1. Set up PostgreSQL database
2. Configure environment variables
3. Set up email backend (SendGrid/SES)
4. Deploy to Heroku/Railway/DigitalOcean

### Frontend (React)
1. Build: `npm run build`
2. Deploy to Vercel/Netlify/Surge

## 🔧 Development

### Adding New Features
1. Create Django models in appropriate app
2. Add serializers and viewsets
3. Update URLs and admin
4. Create React components
5. Wire up API calls

### Email Templates
- Located in `backend/templates/emails/`
- Use Django template syntax
- Include both HTML and text versions

## 📝 API Endpoints

- `GET /api/health/` - Health check
- `GET /api/countries/` - List countries
- `GET /api/briefs/` - User's briefs
- `POST /api/briefs/` - Create brief
- `GET /api/diy-items/` - Catalog items
- `POST /api/diy-interests/` - Submit interest

## 🎨 Design System

- **Colors**: Orange (#f59e0b), Purple (#8b5cf6), Green (#10b981)
- **Typography**: Inter, system fonts
- **Style**: Modern, colorful, Netflix/Spotify inspired
- **Theme**: Dark with gradients and glassmorphism

## 📞 Support

For questions or support, contact us through the website or email admin@example.com.

---

**CelebratePro** - Because effort matters. 🎉
