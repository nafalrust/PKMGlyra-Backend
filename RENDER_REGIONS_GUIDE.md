# 🌍 Render.com - Region Selection Guide

## Available Regions (Per Oktober 2025)

Render.com menyediakan beberapa region untuk deployment:

### **1️⃣ Singapore** 🇸🇬 (RECOMMENDED untuk Indonesia)
- **Code**: `singapore`
- **Latency ke Indonesia**: ~20-50ms
- **Best for**: Indonesia, Malaysia, Asia Tenggara
- **Status**: ✅ Available for Free & Paid plans

### **2️⃣ Oregon (US West)** 🇺🇸
- **Code**: `oregon`
- **Latency ke Indonesia**: ~150-200ms
- **Best for**: West Coast USA, Pacific
- **Status**: ✅ Available for Free & Paid plans

### **3️⃣ Frankfurt (EU Central)** 🇩🇪
- **Code**: `frankfurt`
- **Latency ke Indonesia**: ~180-220ms
- **Best for**: Europe, Middle East
- **Status**: ✅ Available for Free & Paid plans

### **4️⃣ Ohio (US East)** 🇺🇸
- **Code**: `ohio`
- **Latency ke Indonesia**: ~200-250ms
- **Best for**: East Coast USA, South America
- **Status**: ✅ Available for Free & Paid plans

---

## 📊 Latency Comparison (dari Indonesia)

| Region | Avg Latency | Use Case |
|--------|-------------|----------|
| 🇸🇬 Singapore | **20-50ms** | ⭐ BEST - Indonesia, SEA |
| 🇺🇸 Oregon | 150-200ms | USA West Coast |
| 🇩🇪 Frankfurt | 180-220ms | Europe |
| 🇺🇸 Ohio | 200-250ms | USA East Coast |

---

## 🎯 Cara Memilih Region

### **Option 1: Via Dashboard (Saat Create Service)**

1. Login ke Render Dashboard
2. Klik **"New +"** → **"Web Service"**
3. Di bagian configuration:
   ```
   Region: [Dropdown Menu]
   ```
4. Pilih **"Singapore"** (untuk Indonesia)

### **Option 2: Via render.yaml**

File `render.yaml` sudah dikonfigurasi dengan Singapore:

```yaml
services:
  - type: web
    name: pkmglyra-backend
    env: docker
    region: singapore  # <-- Ubah di sini
```

**Options:**
- `singapore` - Asia (Recommended)
- `oregon` - USA West
- `frankfurt` - Europe
- `ohio` - USA East

---

## 🔄 Mengubah Region (Setelah Deploy)

⚠️ **PENTING**: Tidak bisa mengubah region existing service!

### **Cara Migrasi:**

1. **Create New Service** dengan region baru
2. Copy semua Environment Variables
3. Deploy ulang
4. Update DNS/API URL di frontend
5. Delete old service

**Atau pakai script:**
```bash
# Backup environment variables dulu
# Lalu create new service dengan region berbeda
```

---

## 🌐 URL Format

Setelah deploy, URL akan mengikuti format:

```
https://[SERVICE-NAME].onrender.com
```

**Contoh:**
- Service name: `pkmglyra-backend`
- Region: Singapore
- URL: `https://pkmglyra-backend.onrender.com`

**Note**: URL sama untuk semua region, tidak ada suffix region.

---

## 💡 Recommendations

### **Untuk Indonesia:**
```yaml
region: singapore  # ⭐ BEST CHOICE
```

### **Untuk Global Users:**
- Buat multiple deployments di berbagai region
- Gunakan load balancer (CloudFlare, etc.)
- Atau pakai CDN untuk static content

### **Cost Optimization:**
- Free tier: Pilih 1 region terdekat dengan mayoritas users
- Paid tier: Deploy multiple regions jika perlu global coverage

---

## 🧪 Test Latency

Setelah deploy, test latency dari lokasi Anda:

### **Windows (PowerShell):**
```powershell
# Test ping
Test-NetConnection pkmglyra-backend.onrender.com -Port 443

# Test HTTP response time
Measure-Command { Invoke-WebRequest https://pkmglyra-backend.onrender.com/health }
```

### **Linux/Mac:**
```bash
# Test ping
ping pkmglyra-backend.onrender.com

# Test HTTP response time
curl -w "@curl-format.txt" -o /dev/null -s https://pkmglyra-backend.onrender.com/health
```

### **Online Tools:**
- https://www.dotcom-tools.com/website-speed-test
- https://tools.pingdom.com/
- https://www.webpagetest.org/

---

## 📈 Performance Tips

1. **Use Singapore region** untuk user Indonesia
2. **Enable HTTP/2** (otomatis di Render)
3. **Compress responses** (gzip/brotli)
4. **Cache static content**
5. **Use CDN** untuk global reach (CloudFlare, etc.)

---

## 🆘 Troubleshooting

### **Problem: Latency tinggi**
- **Check**: Apakah sudah pilih region Singapore?
- **Solution**: Buat service baru dengan region yang tepat

### **Problem: Tidak bisa pilih Singapore**
- **Check**: Apakah ada quota issue?
- **Solution**: Contact Render support atau coba region lain

### **Problem: Need multiple regions**
- **Solution**: Create separate services per region, use DNS-based routing

---

**Last Updated**: October 31, 2025  
**Recommended Region for Indonesia**: 🇸🇬 **Singapore**
