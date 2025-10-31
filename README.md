---
title: PKMGlyra BackEnd
emoji: 🌍
colorFrom: red
colorTo: purple
sdk: docker
pinned: false
license: apache-2.0
---

# PKMGlyra Backend API

Backend API untuk aplikasi PKMGlyra menggunakan Flask dan Firebase.

## 🚀 Quick Start

### Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Make sure api/key.json exists
# Run the application
python app.py
```

Server will run on `http://localhost:7860`

### Deploy to Hugging Face Space

**Important**: Untuk keamanan, gunakan environment variables!

```bash
# 1. Convert Firebase credentials
python convert_key_to_env.py

# 2. Push to Hugging Face
# (Jangan commit api/key.json!)

# 3. Set environment variable di Hugging Face:
# Settings → Variables and secrets
# Name: FIREBASE_CREDENTIALS
# Value: [output dari step 1]

# 4. Restart Space
```

## 📚 Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - Quick setup commands
- **[HUGGINGFACE_DEPLOYMENT.md](HUGGINGFACE_DEPLOYMENT.md)** - Complete deployment guide
- **[SECURITY.md](SECURITY.md)** - Security best practices
- **[BACKEND_FIX.md](BACKEND_FIX.md)** - Known issues and fixes

## 🔐 Security

⚠️ **NEVER commit `api/key.json` to Git!**

This backend uses environment variables for Firebase credentials in production:
- Local: Uses `api/key.json` (in `.gitignore`)
- Production: Uses `FIREBASE_CREDENTIALS` environment variable

## 🛠️ API Endpoints

### Core Endpoints
- `GET /` - API information
- `GET /health` - Health check
- `POST /api/auth/*` - Authentication endpoints

### Medical Test
- `POST /api/medical-test/submit` - Submit medical test data

### CRUD Operations
- `POST /add` - Add document
- `GET /list` - List documents
- `POST /update` - Update document
- `DELETE /delete` - Delete document

## 🏗️ Project Structure

```
PKMGlyra-Backend/
├── app.py                  # Main application
├── requirements.txt        # Python dependencies
├── Dockerfile             # Docker configuration
├── convert_key_to_env.py  # Helper script
├── api/
│   ├── authAPI.py         # Authentication routes
│   └── key.json          # Firebase credentials (local only, gitignored)
├── models/
│   └── data.py           # Data processing
└── docs/
    ├── QUICKSTART.md
    ├── HUGGINGFACE_DEPLOYMENT.md
    └── SECURITY.md
```

## 🔧 Environment Variables

Required for production deployment:

```env
FIREBASE_CREDENTIALS={"type":"service_account",...}
```

See `.env.example` for template.

## 📦 Tech Stack

- **Flask** - Web framework
- **Firebase Admin SDK** - Database & Auth
- **Flask-CORS** - Cross-origin resource sharing
- **Docker** - Containerization
- **Pandas, NumPy, Scikit-learn** - Data processing & ML

## 🌐 Deployment

Currently deployed on: [Hugging Face Spaces](https://huggingface.co/spaces)

For deployment guide, see [HUGGINGFACE_DEPLOYMENT.md](HUGGINGFACE_DEPLOYMENT.md)

## 🆘 Support

For issues and questions:
1. Check documentation in `/docs`
2. Review [BACKEND_FIX.md](BACKEND_FIX.md) for known issues
3. Contact repository maintainer

---

**Last Updated**: October 31, 2025  
**License**: Apache 2.0
