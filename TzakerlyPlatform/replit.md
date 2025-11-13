# Tzakerly Platform 📚

## Overview
Tzakerly is an educational platform designed specifically for Science Faculty students at Alexandria University. It provides a comprehensive learning management system with role-based access control, video lessons, and downloadable study materials.

## Project Structure
```
.
├── app/
│   ├── __init__.py          # Flask app initialization
│   ├── models.py            # Database models
│   ├── forms.py             # WTForms
│   ├── routes/              # Route handlers
│   │   ├── main.py         # Home page
│   │   ├── auth.py         # Authentication
│   │   ├── student.py      # Student routes
│   │   └── admin.py        # Admin routes
│   ├── templates/           # Jinja2 templates
│   │   ├── base.html       # Base template
│   │   ├── home.html       # Home page
│   │   ├── auth/           # Auth templates
│   │   ├── student/        # Student templates
│   │   └── admin/          # Admin templates
│   └── static/
│       └── uploads/        # File uploads
├── app.py                   # Entry point
└── tzakerly.db             # SQLite database
```

## Technology Stack
- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Authentication**: Flask-Login
- **Forms**: Flask-WTF
- **Frontend**: HTML5, TailwindCSS (Dark Mode), Jinja2
- **Font**: Cairo (Arabic-friendly)

## Features

### User Roles
1. **Super Admin** (admin@tzakerly.com / admin123)
   - Full platform control
   - User management (create Sub Admins, delete users)
   - Complete CRUD operations for all content (subjects, doctors, chapters, lessons)
   - Cannot be deleted or modified by others

2. **Sub Admin**
   - Full CRUD operations: Add, edit, and delete content (subjects, doctors, chapters, lessons)
   - Upload files and manage video links
   - Cannot modify Super Admin permissions
   - Cannot delete users

3. **Student**
   - Browse subjects and doctors
   - Watch video lessons (YouTube embeds)
   - Download study materials (PDF, DOCX, PPT, ZIP, etc.)

### Core Functionality
- **Authentication**: Secure registration and login with role-based access control
- **Subject Management**: Full CRUD - create, edit, delete, and organize subjects
- **Doctor Management**: Full CRUD - add, edit, delete doctors for each subject
- **Chapter Organization**: Full CRUD - structure content with chapters (add, edit, delete)
- **Lesson Delivery**: Full CRUD - manage lessons with video URLs and file attachments
- **File Management**: Upload files from device OR via URL links (multiple files per lesson), download materials for students
- **Profile Management**: Update email and password securely
- **User Administration**: Super Admin can assign Sub Admin roles and delete users

## Design
- **Theme**: Dark mode with custom color scheme
  - Background: #1a1a2e (dark navy)
  - Cards: #16213e (slate)
  - Accent: #0d47a1 (blue)
  - Highlight: #00e676 (neon green)
- **Responsive**: Mobile, tablet, and desktop friendly
- **RTL Support**: Right-to-left layout for Arabic content

## Database Models
1. **User**: Authentication and role management
2. **Subject**: Academic subjects
3. **Doctor**: Instructors for each subject
4. **Chapter**: Content organization
5. **Lesson**: Individual lessons with videos
6. **File**: Downloadable materials

## Default Credentials
- **Super Admin**: admin@tzakerly.com / admin123

## Environment Variables
- `SESSION_SECRET`: Flask session secret key

## Deployment Notes
- Currently using SQLite (suitable for development)
- For production: migrate to PostgreSQL
- File uploads stored in `app/static/uploads/`
- Ready for PythonAnywhere deployment

## Recent Changes
- Initial project setup (Oct 17, 2025)
- Database models created with proper relationships
- Authentication system implemented with three roles
- Admin dashboard built with statistics
- Student interface completed with video player and file downloads
- Dark mode UI with TailwindCSS and Arabic RTL support
- Full CRUD operations implemented for all admin content (subjects, doctors, chapters, lessons)
- Edit functionality added for doctors, chapters, and lessons
- File upload system with support for multiple file types
- Added file upload via URL feature - admins can now upload files by providing direct links (Oct 17, 2025)

## User Preferences
- Platform language: Arabic
- Design: Dark mode theme
- Target audience: Science Faculty, Alexandria University students

## Footer Credit
"تم إنشاء المنصة بواسطة طلاب كلية العلوم ❤️" 
(Platform created by Science Faculty students ❤️)
