# 🔗 Frontend Integration - Update API URL

Panduan mengubah API URL di frontend setelah deploy ke Render.com

---

## 🎯 URL Backend Anda

### **Railway.app** (Recommended) ⭐
```
https://[PROJECT-NAME]-[ENVIRONMENT].up.railway.app
```

**Contoh:**
- Project: `pkmglyra-backend`
- Environment: `production`
- URL: `https://pkmglyra-backend-production.up.railway.app`

### **Render.com**
```
https://[SERVICE-NAME].onrender.com
```

**Contoh:**
- Service name: `pkmglyra-backend`
- URL: `https://pkmglyra-backend.onrender.com`

---

## 📱 Cara Update Frontend

### **1️⃣ React / Next.js / Vue / Angular**

#### **A. Pakai Environment Variables (.env)**

**Buat/Edit file `.env` atau `.env.local`:**

```env
# Development (local backend)
VITE_API_URL=http://localhost:7860
# atau
REACT_APP_API_URL=http://localhost:7860
# atau
NEXT_PUBLIC_API_URL=http://localhost:7860

# Production Railway
VITE_API_URL=https://pkmglyra-backend-production.up.railway.app
REACT_APP_API_URL=https://pkmglyra-backend-production.up.railway.app
NEXT_PUBLIC_API_URL=https://pkmglyra-backend-production.up.railway.app

# Production Render (alternative)
# VITE_API_URL=https://pkmglyra-backend.onrender.com
```

**Untuk production, buat `.env.production`:**

```env
# .env.production (Railway - Recommended)
VITE_API_URL=https://pkmglyra-backend-production.up.railway.app
REACT_APP_API_URL=https://pkmglyra-backend-production.up.railway.app
NEXT_PUBLIC_API_URL=https://pkmglyra-backend-production.up.railway.app

# atau Render
# VITE_API_URL=https://pkmglyra-backend.onrender.com
```

#### **B. Update kode JavaScript/TypeScript:**

**Sebelum (hardcoded):**
```javascript
// ❌ Jangan seperti ini
const API_URL = "http://localhost:7860";

fetch(`${API_URL}/api/auth/login`, {
  method: 'POST',
  // ...
});
```

**Sesudah (pakai environment variable):**

**React (Create React App):**
```javascript
// ✅ Cara yang benar
const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:7860';

// Contoh penggunaan
fetch(`${API_URL}/api/auth/login`, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({ email, password })
});
```

**Vite (React/Vue):**
```javascript
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:7860';
```

**Next.js:**
```javascript
const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:7860';
```

#### **C. Buat API Service File (Best Practice):**

**File: `src/services/api.js` atau `src/config/api.js`**

```javascript
// src/services/api.js

// Auto-detect environment
const isDevelopment = process.env.NODE_ENV === 'development';

// API Base URL
export const API_BASE_URL = isDevelopment
  ? 'http://localhost:7860'  // Local development
  : 'https://pkmglyra-backend-production.up.railway.app';  // Production (Railway)

// API Endpoints
export const API_ENDPOINTS = {
  // Auth
  login: `${API_BASE_URL}/api/auth/login`,
  register: `${API_BASE_URL}/api/auth/register`,
  logout: `${API_BASE_URL}/api/auth/logout`,
  
  // Medical Test
  submitTest: `${API_BASE_URL}/api/medical-test/submit`,
  
  // CRUD
  add: `${API_BASE_URL}/add`,
  list: `${API_BASE_URL}/list`,
  update: `${API_BASE_URL}/update`,
  delete: `${API_BASE_URL}/delete`,
  
  // Health
  health: `${API_BASE_URL}/health`,
};

// Helper function untuk fetch
export const apiCall = async (endpoint, options = {}) => {
  try {
    const response = await fetch(endpoint, {
      ...options,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
    });
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    return await response.json();
  } catch (error) {
    console.error('API call failed:', error);
    throw error;
  }
};
```

**Cara pakai di komponen:**

```javascript
import { API_ENDPOINTS, apiCall } from './services/api';

// Login example
const handleLogin = async (email, password) => {
  try {
    const data = await apiCall(API_ENDPOINTS.login, {
      method: 'POST',
      body: JSON.stringify({ email, password })
    });
    console.log('Login success:', data);
  } catch (error) {
    console.error('Login failed:', error);
  }
};

// Submit medical test example
const submitMedicalTest = async (testData) => {
  try {
    const result = await apiCall(API_ENDPOINTS.submitTest, {
      method: 'POST',
      body: JSON.stringify(testData)
    });
    console.log('Test submitted:', result);
  } catch (error) {
    console.error('Submission failed:', error);
  }
};
```

---

### **2️⃣ Vanilla JavaScript / HTML**

**File: `config.js`**

```javascript
// config.js
const CONFIG = {
  API_URL: window.location.hostname === 'localhost'
    ? 'http://localhost:7860'
    : 'https://pkmglyra-backend-production.up.railway.app'
};
```

**File: `index.html`**

```html
<!DOCTYPE html>
<html>
<head>
  <title>PKMGlyra</title>
</head>
<body>
  <script src="config.js"></script>
  <script>
    // Pakai CONFIG.API_URL
    fetch(`${CONFIG.API_URL}/api/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email: 'test@test.com', password: '123' })
    })
    .then(res => res.json())
    .then(data => console.log(data))
    .catch(err => console.error(err));
  </script>
</body>
</html>
```

---

### **3️⃣ Flutter / Dart**

**File: `lib/config/api_config.dart`**

```dart
class ApiConfig {
  // Debug mode check
  static const bool isDebug = true; // Set false untuk production
  
  // Base URL
  static String get baseUrl {
    if (isDebug) {
      return 'http://localhost:7860'; // Local
    } else {
      return 'https://pkmglyra-backend-production.up.railway.app'; // Production (Railway)
    }
  }
  
  // Endpoints
  static String get loginUrl => '$baseUrl/api/auth/login';
  static String get registerUrl => '$baseUrl/api/auth/register';
  static String get submitTestUrl => '$baseUrl/api/medical-test/submit';
  static String get healthUrl => '$baseUrl/health';
}
```

**Penggunaan:**

```dart
import 'package:http/http.dart' as http;
import 'dart:convert';
import 'config/api_config.dart';

Future<void> login(String email, String password) async {
  final response = await http.post(
    Uri.parse(ApiConfig.loginUrl),
    headers: {'Content-Type': 'application/json'},
    body: jsonEncode({'email': email, 'password': password}),
  );
  
  if (response.statusCode == 200) {
    print('Login success: ${response.body}');
  } else {
    print('Login failed: ${response.statusCode}');
  }
}
```

---

### **4️⃣ Android (Kotlin/Java)**

**File: `ApiConfig.kt`**

```kotlin
object ApiConfig {
    private const val IS_DEBUG = true // Set false untuk production
    
    val BASE_URL: String = if (IS_DEBUG) {
        "http://10.0.2.2:7860" // Android emulator localhost
        // atau "http://localhost:7860" untuk real device
    } else {
        "https://pkmglyra-backend-production.up.railway.app" // Production (Railway)
    }
    
    const val LOGIN_URL = "$BASE_URL/api/auth/login"
    const val REGISTER_URL = "$BASE_URL/api/auth/register"
    const val SUBMIT_TEST_URL = "$BASE_URL/api/medical-test/submit"
}
```

---

### **5️⃣ iOS (Swift)**

**File: `ApiConfig.swift`**

```swift
struct ApiConfig {
    #if DEBUG
    static let baseURL = "http://localhost:7860"
    #else
    static let baseURL = "https://pkmglyra-backend-production.up.railway.app"
    #endif
    
    static let loginURL = "\(baseURL)/api/auth/login"
    static let registerURL = "\(baseURL)/api/auth/register"
    static let submitTestURL = "\(baseURL)/api/medical-test/submit"
}
```

---

## 🔒 CORS Configuration

Jangan lupa update CORS di backend jika perlu whitelist domain frontend!

**Backend (`app.py`) sudah pakai:**
```python
from flask_cors import CORS
CORS(app)  # Allow all origins
```

**Atau specific origins:**
```python
CORS(app, origins=[
    "http://localhost:3000",  # Development
    "https://your-frontend.vercel.app",  # Production
    "https://your-frontend.netlify.app"
])
```

---

## ✅ Testing

### **1. Test dari browser console:**

```javascript
// Test health endpoint
fetch('https://pkmglyra-backend-production.up.railway.app/health')
  .then(res => res.json())
  .then(data => console.log(data));

// Expected: {"success": true, "status": "healthy"}
```

### **2. Test dari terminal:**

```bash
# Windows PowerShell
Invoke-WebRequest https://pkmglyra-backend-production.up.railway.app/health | Select-Object -Expand Content

# Linux/Mac
curl https://pkmglyra-backend-production.up.railway.app/health
```

---

## 📋 Checklist Update Frontend

- [ ] Buat/update `.env` file dengan URL Render
- [ ] Update hardcoded URL menjadi environment variable
- [ ] Test di development mode (localhost)
- [ ] Build production version
- [ ] Test di production dengan URL Render
- [ ] Verify CORS working
- [ ] Test semua API endpoints
- [ ] Update dokumentasi

---

## 🚨 Common Issues

### **Problem: CORS Error**
```
Access to fetch at 'https://...' from origin 'https://...' has been blocked by CORS policy
```

**Solution:**
- Update CORS di backend `app.py`
- Atau deploy frontend ke domain yang sama

### **Problem: Mixed Content (HTTP/HTTPS)**
```
Mixed Content: The page at 'https://...' was loaded over HTTPS, but requested an insecure resource
```

**Solution:**
- Pastikan API URL pakai `https://` bukan `http://`

### **Problem: Connection Refused (localhost)**
```
ERR_CONNECTION_REFUSED
```

**Solution:**
- Pastikan backend running di `localhost:7860`
- Atau sudah switch ke production URL

---

## 📚 Framework-Specific Guides

### **Create React App**
```bash
# .env.local
REACT_APP_API_URL=https://pkmglyra-backend-production.up.railway.app

# Usage
const API_URL = process.env.REACT_APP_API_URL;
```

### **Vite (React/Vue/Svelte)**
```bash
# .env
VITE_API_URL=https://pkmglyra-backend-production.up.railway.app

# Usage
const API_URL = import.meta.env.VITE_API_URL;
```

### **Next.js**
```bash
# .env.local
NEXT_PUBLIC_API_URL=https://pkmglyra-backend-production.up.railway.app

# Usage (Client-side)
const API_URL = process.env.NEXT_PUBLIC_API_URL;

# Usage (Server-side)
const API_URL = process.env.API_URL; // tanpa NEXT_PUBLIC_
```

### **Angular**
```typescript
// environment.ts (development)
export const environment = {
  production: false,
  apiUrl: 'http://localhost:7860'
};

// environment.prod.ts (production)
export const environment = {
  production: true,
  apiUrl: 'https://pkmglyra-backend-production.up.railway.app'
};
```

---

**Last Updated**: October 31, 2025  
**Backend URL (Railway)**: `https://pkmglyra-backend-production.up.railway.app` (ganti dengan URL Anda)  
**Backend URL (Render)**: `https://pkmglyra-backend.onrender.com` (alternative)
