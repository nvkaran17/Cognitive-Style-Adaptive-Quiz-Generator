# 🚀 Streamlit Cloud Deployment Guide

## Prerequisites

1. **GitHub Account** - Create one at [github.com](https://github.com)
2. **Streamlit Cloud Account** - Sign up at [share.streamlit.io](https://share.streamlit.io)
3. **Google Gemini API Key** - Get one from [Google AI Studio](https://makersuite.google.com/app/apikey)

---

## Step-by-Step Deployment

### 1️⃣ Push Your Code to GitHub

Your repository is already at: `https://github.com/nvkaran17/Cognitive-Style-Adaptive-Quiz-Generator.git`

Make sure all the deployment files are committed:

```bash
cd AI_Quiz_Generator_API
git add .
git commit -m "Add Streamlit deployment configuration"
git push origin main
```

**Important files for deployment:**
- ✅ `requirements.txt` - Lists all Python dependencies
- ✅ `.streamlit/config.toml` - Streamlit theme configuration
- ✅ `.streamlit/secrets.toml.template` - Secrets template (NOT the actual secrets!)
- ✅ `.gitignore` - Prevents committing sensitive files
- ✅ `app.py` - Main application (now supports st.secrets)

### 2️⃣ Deploy on Streamlit Cloud

1. **Go to Streamlit Cloud**
   - Visit [share.streamlit.io](https://share.streamlit.io)
   - Click **"Sign in"** and authenticate with GitHub

2. **Create New App**
   - Click **"New app"** button
   - Select your repository: `nvkaran17/Cognitive-Style-Adaptive-Quiz-Generator`
   - **Branch**: `main` (or your default branch)
   - **Main file path**: `AI_Quiz_Generator_API/app.py`
   - **App URL**: Choose a custom URL (e.g., `cognitive-quiz-generator`)

3. **Configure Secrets (CRITICAL)**
   - Before deploying, click **"Advanced settings"**
   - Under **"Secrets"**, add your API key:
   
   ```toml
   GEMINI_API_KEY = "YOUR_ACTUAL_GEMINI_API_KEY_HERE"
   ```
   
   - Replace `YOUR_ACTUAL_GEMINI_API_KEY_HERE` with your real key
   - Click **"Save"**

4. **Deploy**
   - Click **"Deploy!"**
   - Wait 2-3 minutes for initial deployment
   - Your app will be live at: `https://your-app-name.streamlit.app`

### 3️⃣ Post-Deployment

Once deployed, your app will:
- ✅ Automatically use secrets from Streamlit Cloud
- ✅ Restart automatically when you push to GitHub
- ✅ Scale based on usage
- ✅ Have HTTPS enabled by default

---

## 🔐 API Key Management

### For Local Development

1. Create `.streamlit/secrets.toml` from template:
   ```bash
   cp .streamlit/secrets.toml.template .streamlit/secrets.toml
   ```

2. Add your API key to `.streamlit/secrets.toml`:
   ```toml
   GEMINI_API_KEY = "your_key_here"
   ```

3. **NEVER commit** `.streamlit/secrets.toml` (it's in `.gitignore`)

### For Streamlit Cloud

Use the **Secrets** section in your app settings:
1. Go to [share.streamlit.io/apps](https://share.streamlit.io/apps)
2. Click on your app → **Settings** → **Secrets**
3. Add your API key in TOML format
4. Click **"Save"**

---

## 🔄 Updating Your Deployed App

To update your live app:

```bash
# Make changes to your code
git add .
git commit -m "Update feature X"
git push origin main
```

Streamlit Cloud will automatically detect changes and redeploy within 1-2 minutes.

---

## 🛠️ Troubleshooting

### App Won't Start

**Check logs:**
1. Go to your app on Streamlit Cloud
2. Click **"Manage app"** → **"Logs"**
3. Look for error messages

**Common issues:**
- ❌ Missing `GEMINI_API_KEY` in secrets → Add it in app settings
- ❌ Wrong main file path → Should be `AI_Quiz_Generator_API/app.py`
- ❌ Requirements not installing → Check `requirements.txt` syntax

### API Key Errors

If you see "Gemini API key not provided":
1. Verify secrets are set: App Settings → Secrets
2. Check format: `GEMINI_API_KEY = "key_here"` (with quotes)
3. Restart the app: Settings → Reboot

### Slow Performance

Free tier limitations:
- CPU: 1 core
- RAM: 1 GB
- Concurrent users: Limited

**Solutions:**
- Reduce `num_questions` for faster generation
- Use lower `temperature` values
- Consider upgrading to Streamlit Cloud Pro

---

## 📊 Monitoring

### View Usage
- Go to your app → **Analytics** tab
- Track: page views, users, errors

### Resource Usage
- **Settings** → **Resources**
- Monitor: CPU, memory, response time

---

## 🎯 Best Practices

1. **Security**
   - ✅ Never commit API keys to Git
   - ✅ Use `.gitignore` for sensitive files
   - ✅ Rotate API keys periodically

2. **Performance**
   - ✅ Cache expensive operations with `@st.cache_data`
   - ✅ Optimize file uploads (< 200MB recommended)
   - ✅ Use session state efficiently

3. **Updates**
   - ✅ Test locally before pushing
   - ✅ Use meaningful commit messages
   - ✅ Keep dependencies updated

---

## 🔗 Useful Links

- **Your Repo**: https://github.com/nvkaran17/Cognitive-Style-Adaptive-Quiz-Generator
- **Streamlit Docs**: https://docs.streamlit.io
- **Streamlit Community**: https://discuss.streamlit.io
- **Google AI Studio**: https://makersuite.google.com/app/apikey

---

## 📧 Support

If you encounter issues:
1. Check the [Streamlit Community Forum](https://discuss.streamlit.io)
2. Review [Streamlit Cloud Documentation](https://docs.streamlit.io/streamlit-community-cloud)
3. Open an issue on your GitHub repository

---

## ✅ Deployment Checklist

Before going live, verify:

- [ ] Code pushed to GitHub
- [ ] `.gitignore` includes `.env` and `secrets.toml`
- [ ] `requirements.txt` has all dependencies
- [ ] API key added to Streamlit Cloud secrets
- [ ] App deploys without errors
- [ ] Quiz generation works correctly
- [ ] All cognitive styles function properly
- [ ] File uploads work (PDF, DOCX, TXT)
- [ ] Results and metrics display correctly

**🎉 Once complete, your app is live and accessible worldwide!**
