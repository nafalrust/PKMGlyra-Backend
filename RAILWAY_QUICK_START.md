# 🚂 Railway Quick Start - 3 Langkah Saja!

Deploy PKMGlyra Backend ke Railway.app dalam 10 menit!

---

## 🎯 Super Quick (TL;DR)

```bash
# 1. Push ke GitHub
git push origin main

# 2. Deploy ke Railway
# → Login: https://railway.app
# → New Project → Deploy from GitHub → Pilih repo
# → Add Variable: FIREBASE_CREDENTIALS = [paste dari .env.example line 16]

# 3. Done! 🎉
# URL: https://your-app.up.railway.app
```

---

## 🚀 Detailed Steps

### **1️⃣ Push ke GitHub**

```bash
git add .
git commit -m "Ready for Railway deployment"
git push origin main
```

### **2️⃣ Deploy di Railway**

1. **Login**: https://railway.app (pakai GitHub)

2. **New Project**:
   - Click **"New Project"**
   - Select **"Deploy from GitHub repo"**
   - Choose: `PKMGlyra-Backend`
   - Click **"Deploy Now"**

3. **Set Environment Variable**:
   - Project → **Variables** tab
   - Click **"+ New Variable"**
   - Add:
     ```
     FIREBASE_CREDENTIALS
     ```
   - Value: Copy dari `.env.example` baris 16 (sudah 1 baris)
   - Click **"Add"**

4. **Generate Domain**:
   - Settings → **Networking**
   - Click **"Generate Domain"**
   - Dapat URL: `https://xxx.up.railway.app`

### **3️⃣ Update Frontend**

Setelah dapat URL Railway (misal: `https://pkmglyra-backend-production.up.railway.app`):

**Frontend `.env.production`:**
```env
# React/Vite
VITE_API_URL=https://pkmglyra-backend-production.up.railway.app

# atau Create React App
REACT_APP_API_URL=https://pkmglyra-backend-production.up.railway.app

# atau Next.js
NEXT_PUBLIC_API_URL=https://pkmglyra-backend-production.up.railway.app
```

**Di code:**
```javascript
const API_URL = import.meta.env.VITE_API_URL;

fetch(`${API_URL}/api/auth/login`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ email, password })
});
```

---

## ✅ Test Deployment

```bash
# PowerShell - Test health endpoint
Invoke-WebRequest https://your-app.up.railway.app/health | Select-Object -Expand Content

# Expected:
# {"success": true, "status": "healthy"}
```

---

## 🔑 Firebase Credentials

**Cara cepat dapat value untuk `FIREBASE_CREDENTIALS`:**

1. Open file: `.env.example`
2. Copy **baris 16** (sudah dalam format 1 baris)
3. Paste di Railway Variables

**Format:** Harus 1 baris JSON seperti ini:
```json
{"type":"service_account","project_id":"pkmglyra-database",...}
```

---

## 💰 Pricing

- 💵 **$5 free credit** per bulan (trial)
- ✅ **Tidak sleep** (always on)
- 📊 Usage-based setelah trial: ~$3-5/month
- 🚀 Jauh lebih baik dari Render free tier!

---

## 🌍 URL Structure

Setelah deploy:

```
https://[PROJECT-NAME]-[ENVIRONMENT].up.railway.app
```

**Contoh:**
- `https://pkmglyra-backend-production.up.railway.app`

**Custom Domain (Optional):**
```
https://api.yourdomain.com
```

---

## 🔄 Auto-Deploy

Railway **otomatis deploy** setiap push ke `main` branch.

**Update aplikasi:**
```bash
# Edit code → commit → push
git add .
git commit -m "Update feature X"
git push origin main

# Railway auto-deploy dalam ~2-3 menit ⚡
```

---

## 📊 Monitoring

**View Logs:**
1. Dashboard → Your Project
2. Click service → **Logs** tab
3. Real-time logs streaming

**View Metrics:**
- CPU usage
- Memory usage
- Network traffic
- Cost estimate

---

## 🐛 Common Issues

### **Problem: Deploy failed**
**Solution:**
```bash
# Check logs
railway logs

# Force rebuild
railway up --force
```

### **Problem: Firebase error**
**Solution:**
- Re-check `FIREBASE_CREDENTIALS` format
- Pastikan 1 baris JSON (no line breaks)
- Redeploy

### **Problem: Can't access app**
**Solution:**
- Check logs untuk errors
- Verify health endpoint: `/health`
- Ensure `PORT` env var dipakai ✅ (sudah OK)

---

## 💡 Pro Tips

1. **Multiple Environments**
   - Create staging & production
   - Different configs per environment

2. **Cost Monitoring**
   - Check Metrics regularly
   - Set resource limits if needed

3. **Custom Domain**
   - Free SSL included
   - Add via Settings → Networking

4. **Database**
   - Add PostgreSQL/Redis via Railway
   - 1-click integration

---

## 📚 Documentation

- **Full Guide**: [RAILWAY_DEPLOYMENT.md](RAILWAY_DEPLOYMENT.md)
- **Frontend Setup**: [FRONTEND_INTEGRATION.md](FRONTEND_INTEGRATION.md)
- **Railway Docs**: https://docs.railway.app

---

## ⚡ Railway vs Render

| Feature | Railway | Render |
|---------|---------|--------|
| **Pricing** | $5 credit → ~$3-5/mo | Free (with sleep) |
| **Sleep** | ❌ No sleep | ✅ Sleeps after 15min |
| **Deploy Speed** | ⚡ 2-3 min | 🐌 5-10 min |
| **Auto Deploy** | ✅ Yes | ✅ Yes |
| **Custom Domain** | ✅ Free SSL | ✅ Free SSL |
| **DX** | 🌟 Excellent | 👍 Good |
| **Uptime** | 99.9%+ | 99%+ |

**Verdict:** Railway > Render untuk production! 🏆

---

**Total Time**: ~10 menit  
**Cost**: $5 free → ~$3-5/month  
**Uptime**: Always on (no sleep!)

**Siap deploy! 🚂💨**
