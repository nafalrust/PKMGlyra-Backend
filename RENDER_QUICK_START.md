# ✅ Render.com Deployment Checklist

## Quick Summary - Yang Sudah Disesuaikan:

### ✅ **File yang Sudah Dimodifikasi:**
1. **`app.py`** - Port configuration sudah pakai `PORT` env variable
2. **`Dockerfile`** - Sudah support dynamic port dari Render
3. **`render.yaml`** - Config file untuk Render (BARU)
4. **`RENDER_DEPLOYMENT.md`** - Panduan lengkap deployment (BARU)

---

## 🚀 Quick Start - 3 Langkah Saja!

### **1️⃣ Push ke GitHub**
```bash
git add .
git commit -m "Ready for Render deployment"
git push origin main
```

### **2️⃣ Buat Web Service di Render**
1. Login ke https://dashboard.render.com
2. Klik **"New +"** → **"Web Service"**
3. Connect repository `PKMGlyra-Backend`
4. Pilih settings:
   - **Runtime**: Docker
   - **Region**: Singapore (untuk Indonesia) 🇸🇬
     > 📖 Lihat [RENDER_REGIONS_GUIDE.md](RENDER_REGIONS_GUIDE.md) untuk pilihan region lainnya
   - **Plan**: Free (atau Starter)

### **3️⃣ Set Environment Variable**
Di Render Dashboard, tambahkan:
- **Key**: `FIREBASE_CREDENTIALS`
- **Value**: [Copy isi file `api/key.json` Anda, jadikan 1 baris]

Klik **"Create Web Service"** → Done! 🎉

---

## 🔑 Cara Mendapatkan FIREBASE_CREDENTIALS:

### **Option A: Manual (Cepat)**
1. Buka `api/key.json` dengan text editor
2. Copy seluruh isi (harus valid JSON)
3. Hilangkan line breaks (jadikan 1 baris)
4. Paste ke Render Environment Variable

### **Option B: Dari `.env.example`**
File `.env.example` sudah berisi contoh format.
Copy value `FIREBASE_CREDENTIALS` dari baris 16.

---

## ⚠️ PENTING - Sebelum Deploy!

### **Pastikan:**
- [ ] File `api/key.json` TIDAK ter-commit ke Git
- [ ] Sudah push semua perubahan ke GitHub
- [ ] Firebase credentials sudah siap (JSON format)
- [ ] Sudah punya akun Render.com

### **Test Lokal Dulu:**
```bash
# Set environment variable lokal (PowerShell)
$env:PORT = "8000"
python app.py

# Test endpoint
curl http://localhost:8000/health
```

**Expected response:**
```json
{"success": true, "status": "healthy"}
```

---

## 📊 Setelah Deploy - Monitoring

### **Check Status:**
```bash
# Ganti dengan URL Render Anda
curl https://your-app-name.onrender.com/health
curl https://your-app-name.onrender.com/
```

### **View Logs:**
Dashboard → Your Service → Logs tab

### **Common Issues:**
| Problem | Solution |
|---------|----------|
| Deploy failed | Check logs, verify `requirements.txt` |
| Firebase error | Re-check `FIREBASE_CREDENTIALS` format |
| App not responding | Verify PORT env var, check health endpoint |
| App sleeping (Free) | Normal behavior, upgrade to Starter plan |

---

## 🔄 Update Aplikasi (Setelah Deploy)

Setiap kali ada perubahan code:
```bash
git add .
git commit -m "Update feature X"
git push origin main
```

Render akan **auto-deploy** otomatis! (займет ~3-5 menit)

---

## 💡 Pro Tips

1. **Free Tier Limitations:**
   - Sleep after 15 min inactivity
   - First request setelah sleep akan lambat (~30s)
   - Recommendation: Upgrade ke Starter ($7/month) untuk production

2. **Custom Domain:**
   - Settings → Custom Domain
   - Add CNAME record di DNS Anda

3. **Environment Secrets:**
   - Jangan hardcode credentials di code
   - Selalu pakai Environment Variables

4. **Health Check:**
   - Render otomatis ping `/health` endpoint
   - Pastikan endpoint ini always available

---

## 📱 Contact & Support

- **Render Docs**: https://render.com/docs
- **Render Status**: https://status.render.com
- **Firebase Console**: https://console.firebase.google.com

---

## 🎯 Next Steps Setelah Deploy

1. ✅ Test semua endpoint API
2. ✅ Update frontend dengan URL Render baru
   > 📖 Lihat [FRONTEND_INTEGRATION.md](FRONTEND_INTEGRATION.md) untuk panduan lengkap
3. ✅ Setup monitoring (optional: UptimeRobot)
4. ✅ Configure custom domain (optional)
5. ✅ Setup CI/CD (sudah otomatis via GitHub)

---

## 📚 Additional Documentation

- **[RENDER_DEPLOYMENT.md](RENDER_DEPLOYMENT.md)** - Panduan deployment lengkap
- **[RENDER_REGIONS_GUIDE.md](RENDER_REGIONS_GUIDE.md)** - Pilihan region & latency
- **[FRONTEND_INTEGRATION.md](FRONTEND_INTEGRATION.md)** - Cara update API URL di frontend

---

**Total Time to Deploy**: ~15-20 menit (first time)  
**Cost**: $0 (Free tier) atau $7/month (Starter)

**Good luck! 🚀**
