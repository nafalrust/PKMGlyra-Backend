# 🚀 Deployment Guide: Render.com

Panduan lengkap untuk deploy PKMGlyra Backend ke Render.com

## 📋 Prerequisites

1. ✅ Akun GitHub (repository sudah push)
2. ✅ Akun Render.com ([daftar gratis](https://render.com))
3. ✅ File `api/key.json` (Firebase credentials) - **JANGAN di-commit**

---

## 🛠️ Langkah-Langkah Deployment

### **Step 1: Persiapan Repository**

Pastikan perubahan sudah di-commit dan push ke GitHub:

```bash
git add .
git commit -m "Prepare for Render.com deployment"
git push origin main
```

**⚠️ PENTING**: Pastikan `api/key.json` TIDAK ter-commit (sudah ada di `.gitignore`)

---

### **Step 2: Buat Web Service di Render**

1. **Login ke Render.com**
   - Kunjungi: https://dashboard.render.com
   - Login dengan GitHub

2. **New Web Service**
   - Klik tombol **"New +"** → **"Web Service"**
   - Connect repository: `PKMGlyra-Backend`
   - Klik **"Connect"**

3. **Configure Service**
   ```
   Name:            pkmglyra-backend (atau nama lain)
   Region:          Singapore (pilih terdekat)
   Branch:          main
   Runtime:         Docker
   Instance Type:   Free (atau Starter jika butuh lebih power)
   ```

4. **Environment Variables** (PENTING! 🔑)
   
   Klik **"Advanced"** → **"Add Environment Variable"**
   
   | Key | Value |
   |-----|-------|
   | `FIREBASE_CREDENTIALS` | [Isi dengan JSON credentials - lihat Step 3] |
   | `PYTHON_VERSION` | `3.10.11` (optional) |

---

### **Step 3: Setup Firebase Credentials**

Render.com memerlukan Firebase credentials sebagai **Environment Variable**.

#### **Cara 1: Manual (Recommended untuk keamanan)**

1. Buka file `api/key.json` lokal Anda
2. Copy seluruh isi file (harus valid JSON)
3. **Minify** JSON menjadi 1 baris (hapus line breaks):
   - Gunakan tool online: https://codebeautify.org/jsonminifier
   - Atau manual: hapus semua enter/newline
4. Paste ke Environment Variable `FIREBASE_CREDENTIALS` di Render Dashboard

**Contoh format (1 baris):**
```json
{"type":"service_account","project_id":"pkmglyra-database","private_key_id":"xxx","private_key":"-----BEGIN PRIVATE KEY-----\nxxx\n-----END PRIVATE KEY-----\n","client_email":"xxx@xxx.iam.gserviceaccount.com",...}
```

#### **Cara 2: Script (Sudah ada file convert)**

Jika ada `convert_key_to_env.py`:
```bash
python convert_key_to_env.py
# Copy output dan paste ke Render
```

---

### **Step 4: Deploy**

1. Klik **"Create Web Service"**
2. Render akan otomatis:
   - Build Docker image
   - Deploy container
   - Assign public URL

**⏱️ First deploy**: ~5-10 menit

---

### **Step 5: Verifikasi**

Setelah deploy selesai, test endpoint:

```bash
# Health check
curl https://pkmglyra-backend.onrender.com/health

# Root endpoint
curl https://pkmglyra-backend.onrender.com/
```

**Expected Response:**
```json
{
  "success": true,
  "status": "healthy"
}
```

---

## 🔧 Configuration Details

### **Auto-Deploy (Optional)**

Render secara default akan auto-deploy setiap kali ada push ke branch `main`.

**Disable auto-deploy:**
- Dashboard → Settings → Build & Deploy
- Toggle OFF "Auto-Deploy"

### **Custom Domain (Optional)**

1. Dashboard → Settings → Custom Domain
2. Add domain: `api.yourdomain.com`
3. Update DNS records sesuai instruksi Render

---

## 🐛 Troubleshooting

### **Problem: Deploy failed - "ModuleNotFoundError"**

**Solution:**
```bash
# Pastikan requirements.txt lengkap
pip freeze > requirements.txt
git add requirements.txt
git commit -m "Update requirements.txt"
git push
```

### **Problem: "Firebase credentials error"**

**Solution:**
1. Cek format JSON di Environment Variable (harus valid, 1 baris)
2. Pastikan tidak ada karakter escaped yang salah
3. Re-paste credentials dengan hati-hati
4. Restart service: Dashboard → Manual Deploy → "Clear build cache & deploy"

### **Problem: "Application failed to respond"**

**Solution:**
1. Cek logs: Dashboard → Logs
2. Pastikan port binding benar (sudah pakai `PORT` env var)
3. Verifikasi health check endpoint `/health` works

### **Problem: Free tier sleeping**

Render Free tier akan sleep setelah 15 menit inactivity.

**Solution:**
- Upgrade ke Starter plan ($7/month)
- Atau gunakan uptime monitoring (misalnya: UptimeRobot)

---

## 📊 Monitoring & Logs

### **View Logs**
Dashboard → Your Service → Logs tab

### **Metrics**
Dashboard → Your Service → Metrics tab
- CPU usage
- Memory usage
- Request count

---

## 💰 Pricing

| Plan | Price | Features |
|------|-------|----------|
| **Free** | $0 | 750 hours/month, sleeps after 15min inactivity |
| **Starter** | $7/month | Always on, custom domain, 0.5GB RAM |
| **Standard** | $25/month | 2GB RAM, priority support |

**Recommendation**: 
- Development → Free
- Production → Starter atau Standard

---

## 🔐 Security Best Practices

1. ✅ **NEVER** commit `api/key.json` to Git
2. ✅ Gunakan Environment Variables untuk secrets
3. ✅ Enable HTTPS (otomatis di Render)
4. ✅ Rotate Firebase credentials secara berkala
5. ✅ Monitor access logs

---

## 📚 Additional Resources

- [Render Docs](https://render.com/docs)
- [Docker on Render](https://render.com/docs/docker)
- [Environment Variables](https://render.com/docs/environment-variables)

---

## 🆘 Need Help?

- **Render Support**: https://render.com/docs/support
- **Firebase Issues**: Check Firebase Console
- **Code Issues**: Repository Issues page

---

**Last Updated**: October 31, 2025  
**Tested On**: Render.com Free & Starter plans

---

## ✅ Checklist Deployment

Sebelum deploy, pastikan:

- [ ] Code sudah di-push ke GitHub
- [ ] `api/key.json` tidak ter-commit (cek `.gitignore`)
- [ ] `requirements.txt` up-to-date
- [ ] Sudah siap Firebase credentials (JSON format)
- [ ] Sudah baca troubleshooting section
- [ ] Health endpoint `/health` berfungsi lokal
- [ ] Port configuration sudah pakai `PORT` env var

**Selamat deploy! 🎉**
