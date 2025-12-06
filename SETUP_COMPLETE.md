# SecureNet-Monitor - Setup Complete

## ✅ Installation Summary

**Location**: `~/Documents/SecureNet-Monitor`

### What Was Done:
1. ✅ Cloned repository from GitHub
2. ✅ Created Python virtual environment
3. ✅ Installed dependencies (Flask, Scapy)
4. ✅ Created startup script (`start_monitor.sh`)
5. ✅ Fixed syntax errors in app.py
6. ✅ Created usage documentation

---

## 🚀 HOW TO START THE APPLICATION

### Method 1: Using the Startup Script (Recommended)

```bash
cd ~/Documents/SecureNet-Monitor
./start_monitor.sh
```

### Method 2: Manual Start

```bash
cd ~/Documents/SecureNet-Monitor
source venv/bin/activate
sudo python app.py
```

**Important**: You'll need to enter your Mac password when prompted (required for network packet capture).

---

## 💻 HOW TO USE IT

### Step 1: Start the Application
Run one of the commands above in Terminal.

### Step 2: Access the Dashboard
1. Open your web browser (Safari, Chrome, Firefox, etc.)
2. Go to: **http://localhost:5001**

### Step 3: Monitor Your Network
The dashboard provides:
- **Real-time network traffic feed**
- **Threat detection alerts** (port scans, DDoS, brute force attempts)
- **Historical analysis charts**
- **Live traffic visualization**

### Step 4: Stop the Application
Press `Ctrl+C` in the Terminal window where the app is running.

---

## ⚠️ Important Notes

- **Requires sudo/admin access**: The app needs elevated privileges to capture network packets
- **Keep Terminal open**: Don't close the Terminal window while the app is running
- **Port 5000**: Make sure no other application is using port 5000
- **Network interface**: The app automatically detects your active network interface

---

## 📁 File Locations

- **Project Directory**: `~/Documents/SecureNet-Monitor`
- **Startup Script**: `~/Documents/SecureNet-Monitor/start_monitor.sh`
- **Main Application**: `~/Documents/SecureNet-Monitor/app.py`
- **Virtual Environment**: `~/Documents/SecureNet-Monitor/venv/`
- **Database**: Created automatically in project directory on first run

---

## 🔧 Troubleshooting

### Application won't start
- Verify you're in the correct directory: `~/Documents/SecureNet-Monitor`
- Make sure virtual environment is activated (you should see `(venv)` in your prompt)
- Check that you entered your password correctly

### Can't access dashboard
- Ensure the application is running (check Terminal for errors)
- Try http://127.0.0.1:5000 instead
- Verify no other app is using port 5000

### Permission errors
- The app requires `sudo` for packet capture
- Make sure you're running with `sudo python app.py` or using the startup script

---

## 📝 Repository Information

**GitHub**: https://github.com/KennJames78/SecureNet-Monitor

**Note**: The original repository contained syntax errors in the SQL queries which have been fixed during setup.

---

## 🎯 Quick Reference Card

```
┌─────────────────────────────────────────────────┐
│  SecureNet-Monitor Quick Reference              │
├─────────────────────────────────────────────────┤
│  START:  cd ~/Documents/SecureNet-Monitor       │
│          ./start_monitor.sh                     │
│                                                 │
│  ACCESS: http://localhost:5000                  │
│                                                 │
│  STOP:   Press Ctrl+C in Terminal              │
└─────────────────────────────────────────────────┘
```

---

**Setup completed on**: December 5, 2025
**Status**: Ready to use
