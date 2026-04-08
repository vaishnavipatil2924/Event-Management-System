# Shri Datt Events - Django Event Management System

A beautiful, professional event management website built with Django and Bootstrap.

## Features

### 🎨 Beautiful Design
- Modern, responsive design with Bootstrap 5
- Gradient backgrounds and smooth animations
- Mobile-friendly interface
- Professional color scheme

### 👤 User Authentication
- User registration and login
- Secure password handling
- User dashboard for bookings
- Protected routes for authenticated users

### 📅 Event Management
- Event listing and details
- Event booking system
- User booking history
- Event gallery with image uploads

### 🖼️ Gallery System
- Image gallery for events
- Responsive grid layout
- Lightbox modal for viewing images
- Sample gallery items included

## Installation & Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd shri-datt-events
   ```

2. **Create virtual environment**
   ```bash
   python -m venv myenv
   myenv\Scripts\activate  # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install django pillow
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the server**
   ```bash
   python manage.py runserver
   ```

## Usage

### Admin Panel
- Access at `/admin/`
- Login with superuser credentials
- Add events and gallery images

### User Features
- **Home**: Beautiful landing page with services overview
- **Gallery**: View event photos and memories
- **Register/Login**: Create account or sign in
- **My Bookings**: View your event bookings (login required)
- **Event Details**: View specific event information

## Project Structure

```
shri_datt_events/
├── events/
│   ├── models.py          # Event, Booking, Gallery models
│   ├── views.py           # All view functions
│   ├── urls.py            # URL routing
│   ├── templates/
│   │   ├── events/
│   │   │   ├── base.html      # Main template with navbar
│   │   │   ├── home.html      # Beautiful home page
│   │   │   ├── event_detail.html
│   │   │   ├── my_bookings.html
│   │   │   └── gallery.html
│   │   └── registration/
│   │       ├── login.html
│   │       └── register.html
│   └── admin.py
├── shri_datt_events/
│   ├── settings.py        # Django settings
│   ├── urls.py           # Main URL configuration
│   └── wsgi.py
├── db.sqlite3            # SQLite database
└── manage.py
```

## Technologies Used

- **Django 6.0**: Web framework
- **Bootstrap 5**: CSS framework
- **Pillow**: Image processing
- **SQLite**: Database
- **HTML5/CSS3**: Frontend markup and styling

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License.

---

**Contact**: info@shridattevents.com
**Phone**: +1 (555) 123-4567