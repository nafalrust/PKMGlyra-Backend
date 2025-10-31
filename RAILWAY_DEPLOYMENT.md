# 🚂 Railway.app Deployment Guide

Panduan lengkap deploy PKMGlyra Backend ke Railway.app

---

## 🌟 Kenapa Railway?

✅ **Lebih mudah** dari Render.com  
✅ **Lebih cepat** build & deploy  
✅ **Gratis $5/bulan** credit (cukup untuk small project)  
✅ **Tidak sleep** seperti Render free tier  
✅ **Custom domain** gratis  
✅ **Better DX** (Developer Experience)  

---

## 📋 Prerequisites

1. ✅ Akun GitHub (repository sudah push)
2. ✅ Akun Railway.app ([daftar gratis](https://railway.app))
3. ✅ File `api/key.json` (Firebase credentials) - **JANGAN di-commit**

---

## 🚀 Deployment Steps

### **Step 1: Persiapan Repository**

Pastikan perubahan sudah di-commit dan push ke GitHub:

```bash
git add .
git commit -m "Prepare for Railway deployment"
git push origin main
```

**⚠️ PENTING**: Pastikan `api/key.json` TIDAK ter-commit (sudah ada di `.gitignore`)

---

### **Step 2: Deploy ke Railway**

#### **Option A: Via Dashboard (Recommended)**

1. **Login ke Railway**
   - Kunjungi: https://railway.app
   - Login dengan GitHub

2. **New Project**
   - Dashboard → **"New Project"**
   - Pilih **"Deploy from GitHub repo"**
   - Search dan pilih: `PKMGlyra-Backend`
   - Klik **"Deploy Now"**

3. **Railway Auto-Detect**
   Railway akan otomatis:
   - ✅ Detect Dockerfile
   - ✅ Build image
   - ✅ Assign public URL
   - ✅ Deploy container

#### **Option B: Via Railway CLI**

```bash
# Install Railway CLI
npm i -g @railway/cli
# atau
brew install railway  # Mac

# Login
railway login

# Initialize
railway init

# Deploy
railway up
```

---

### **Step 3: Set Environment Variables**

Setelah deploy, tambahkan Firebase credentials:

1. **Via Dashboard:**
   - Project → **Variables** tab
   - Click **"+ New Variable"**
   - Add:
     ```
     Key: FIREBASE_CREDENTIALS
     Value: [Paste JSON dari .env.example baris 16]
     ```

2. **Via CLI:**
   ```bash
   railway variables set FIREBASE_CREDENTIALS='{"type":"service_account",...}'
   ```

**⚠️ PENTING**: Value harus dalam 1 baris (sudah format di `.env.example`)

---

### **Step 4: Generate Public Domain**

Railway memberikan domain gratis:

1. **Settings** tab → **Networking** section
2. Click **"Generate Domain"**
3. Akan dapat URL seperti:
   ```
   https://pkmglyra-backend-production.up.railway.app
   ```

**Custom Domain (Optional):**
1. Settings → Networking → Custom Domain
2. Add domain: `api.yourdomain.com`
3. Update CNAME record sesuai instruksi

---

### **Step 5: Verify Deployment**

Test endpoint:

```bash
# PowerShell
$url = "https://your-app.up.railway.app"
Invoke-WebRequest "$url/health" | Select-Object -Expand Content

# Expected response:
# {"success": true, "status": "healthy"}
```

---

## 🔧 Railway Configuration

### **File: `railway.json`** (Sudah dibuat)

```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "DOCKERFILE",
    "dockerfilePath": "Dockerfile"
  },
  "deploy": {
    "startCommand": "python app.py",
    "healthcheckPath": "/health",
    "healthcheckTimeout": 100,
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
```

### **Environment Variables**

Railway otomatis inject beberapa variables:

| Variable | Description | Auto-Set |
|----------|-------------|----------|
| `PORT` | Port aplikasi akan listen | ✅ Yes |
| `RAILWAY_ENVIRONMENT` | Environment (production/staging) | ✅ Yes |
| `RAILWAY_PUBLIC_DOMAIN` | Public domain URL | ✅ Yes |

**Yang perlu Anda set manual:**
- `FIREBASE_CREDENTIALS` - Firebase service account JSON

---

## 📊 Pricing & Resources

### **Free Tier (Trial)**
- 💵 **$5 free credit** per bulan
- 🕐 **500 hours** execution time
- 💾 **1GB RAM, 1 vCPU** per service
- ✅ **Tidak sleep** (always on)
- ✅ Unlimited projects

### **Pay-as-you-go** (Setelah trial)
- 💵 **$5/month** usage (~$0.000231/GB/min)
- Hanya bayar yang dipakai
- Scale otomatis sesuai kebutuhan

**Estimasi cost untuk small project:**
- CPU: ~$2-3/month
- RAM: ~$1-2/month
- **Total: ~$3-5/month** (sangat affordable!)

---

## 🌍 Regional Deployment

Railway automatically deploys to **US West (Oregon)** by default.

**For better performance in Indonesia:**
Railway belum support region selection (coming soon), tapi:
- ✅ Use CDN (Cloudflare) untuk cache
- ✅ Optimize response payload
- ✅ Use compression (gzip)

**Latency dari Indonesia:** ~150-200ms (cukup bagus untuk backend API)

---

## 🔄 CI/CD & Auto-Deploy

### **Auto-Deploy (Default)**

Railway otomatis deploy setiap kali ada push ke `main` branch.

**Disable auto-deploy:**
1. Settings → Service → Environment
2. Toggle OFF "Automatic Deployments"

### **Deploy Specific Branch**

1. Settings → Service → Source
2. Change branch: `main` → `production`

### **Rollback**

1. Deployments tab
2. Pilih deployment sebelumnya
3. Click **"Redeploy"**

---

## 📈 Monitoring & Logs

### **View Logs**

**Via Dashboard:**
- Project → Service → **Logs** tab
- Real-time streaming logs
- Filter by level (info, error, warn)

**Via CLI:**
```bash
railway logs
```

### **Metrics**

Dashboard menampilkan:
- 📊 CPU usage
- 💾 Memory usage
- 🌐 Network traffic
- 💵 Cost estimates

### **Health Checks**

Railway otomatis ping `/health` endpoint:
- Interval: 30 seconds
- Timeout: 100 seconds (set di `railway.json`)

---

## 🐛 Troubleshooting

### **Problem: Deploy failed - Build error**

**Check:**
```bash
railway logs --deployment <deployment-id>
```

**Common fixes:**
- Verify Dockerfile syntax
- Check `requirements.txt` complete
- Ensure no missing dependencies

### **Problem: "Application failed to respond"**

**Solution:**
1. Verify `PORT` env var dipakai di `app.py` ✅ (sudah disesuaikan)
2. Check health endpoint accessible: `/health`
3. View logs untuk error details

### **Problem: Firebase credentials error**

**Solution:**
1. Re-check `FIREBASE_CREDENTIALS` format (harus 1 baris JSON)
2. Pastikan tidak ada karakter escaped yang salah
3. Redeploy: `railway up --force`

### **Problem: Out of memory**

**Solution:**
1. Check Metrics → Memory usage
2. Optimize code (reduce memory footprint)
3. Upgrade resources (Settings → Resources)

---

## 🔐 Security Best Practices

1. ✅ **Environment Variables**
   - NEVER commit secrets to Git
   - Use Railway Variables for credentials

2. ✅ **HTTPS**
   - Railway provides HTTPS automatically
   - All `.railway.app` domains are SSL-enabled

3. ✅ **Private Networking**
   - Use Railway's private networking for services
   - Only expose necessary endpoints

4. ✅ **Access Control**
   - Add authentication to sensitive endpoints
   - Use CORS properly (sudah di-setup di `app.py`)

---

## 💡 Pro Tips

### **1. Environment Management**

Create multiple environments:
```bash
railway environment create staging
railway environment create production
```

### **2. Database Integration**

Add PostgreSQL/MySQL/Redis:
1. Dashboard → **"+ New"** → Database
2. Railway auto-inject connection string
3. Access via env var

### **3. Cost Optimization**

- Set resource limits (Settings → Resources)
- Monitor usage (Metrics tab)
- Remove unused services

### **4. Custom Domain with Cloudflare**

1. Add domain to Railway
2. Point CNAME to Railway URL
3. Enable Cloudflare proxy (orange cloud)
4. Benefits:
   - ✅ CDN caching
   - ✅ DDoS protection
   - ✅ Better global performance

---

## 📚 Additional Resources

- **Railway Docs**: https://docs.railway.app
- **Railway CLI**: https://docs.railway.app/develop/cli
- **Railway Status**: https://status.railway.app
- **Community**: https://discord.gg/railway

---

## 🆘 Support

- **Railway Help**: https://help.railway.app
- **Discord**: https://discord.gg/railway (Very responsive!)
- **GitHub Issues**: Repository issues page

---

## ✅ Deployment Checklist

Sebelum deploy:

- [ ] Code sudah di-push ke GitHub
- [ ] `api/key.json` tidak ter-commit
- [ ] `railway.json` ada di root folder
- [ ] Firebase credentials sudah siap (JSON format)
- [ ] Health endpoint `/health` works locally
- [ ] Port configuration pakai `PORT` env var ✅

Setelah deploy:

- [ ] Domain sudah di-generate
- [ ] Environment variables sudah di-set
- [ ] Health check passing
- [ ] All endpoints tested
- [ ] Frontend sudah update API URL

---

**Deployment Time**: ~5-10 menit (first time)  
**Cost**: $5 free credit → ~$3-5/month after  
**Uptime**: 99.9%+ (no sleeping!)

**Happy deploying! 🚂💨**
