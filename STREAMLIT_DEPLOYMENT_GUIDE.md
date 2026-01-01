# 🚀 Deploy StageCraft AI to Streamlit Community Cloud

## Your Repository is Ready!

Your code has been successfully pushed to GitHub:
**https://github.com/MCMILLCM00/stagecraft-ai-virtual-staging**

---

## Quick Deploy to Streamlit Community Cloud (5 Minutes)

### Step 1: Go to Streamlit Community Cloud
Visit: **https://share.streamlit.io/**

### Step 2: Sign In
- Click "Continue to sign-in"
- Choose "Continue with GitHub" (recommended since your code is on GitHub)
- Authorize Streamlit to access your GitHub account

### Step 3: Deploy Your App
1. Click the **"New app"** button (top right)
2. Fill in the deployment form:
   - **Repository**: `MCMILLCM00/stagecraft-ai-virtual-staging`
   - **Branch**: `main`
   - **Main file path**: `app.py`
   - **App URL** (optional): Choose a custom subdomain like `stagecraft-ai` or leave default

3. Click **"Deploy!"**

### Step 4: Wait for Deployment
- Streamlit will automatically:
  - Install dependencies from `requirements.txt`
  - Launch your app
  - Provide a permanent public URL

- Deployment typically takes 2-3 minutes

### Step 5: Get Your Permanent URL
Once deployed, you'll receive a permanent URL like:
- `https://stagecraft-ai.streamlit.app/` (if you chose custom subdomain)
- OR `https://[username]-stagecraft-ai-virtual-staging-app-[hash].streamlit.app/`

---

## Your Permanent URL Will Be:

After deployment, your app will be available 24/7 at the Streamlit-provided URL. This URL:
- ✅ Is permanent and doesn't expire
- ✅ Automatically updates when you push to GitHub
- ✅ Includes free SSL (HTTPS)
- ✅ Has no usage limits for public apps
- ✅ Supports custom domains (with paid plan)

---

## Alternative: Deploy via Streamlit CLI (Advanced)

If you prefer command-line deployment:

```bash
# Install Streamlit CLI
pip install streamlit

# Login to Streamlit
streamlit login

# Deploy from your repository
streamlit deploy
```

---

## Post-Deployment Checklist

After your app is deployed:

### ✅ Test the App
1. Visit your permanent URL
2. Enter your OpenAI API key in the sidebar
3. Upload a test room image
4. Generate a staged version
5. Download the result

### ✅ Share Your App
- Share the permanent URL with clients
- Add it to your website or marketing materials
- Include it in your email signature

### ✅ Monitor Usage
- Check the Streamlit dashboard for analytics
- Monitor app performance and errors
- Review logs if issues occur

---

## Updating Your Deployed App

To update your app after deployment:

```bash
# Make changes to your code locally
cd stagecraft-ai

# Commit and push to GitHub
git add .
git commit -m "Update: [describe your changes]"
git push origin main
```

**Streamlit will automatically redeploy** your app within 1-2 minutes after detecting the GitHub push!

---

## Custom Domain Setup (Optional)

To use your own domain (e.g., `stagecraft.yourdomain.com`):

1. Upgrade to Streamlit Teams plan
2. Go to app settings in Streamlit dashboard
3. Add your custom domain
4. Update your DNS records as instructed
5. Enable SSL (automatic)

---

## Cost Information

### Free Tier (Community Cloud)
- ✅ **Unlimited public apps**
- ✅ **Unlimited viewers**
- ✅ **1 GB RAM per app**
- ✅ **1 CPU core per app**
- ✅ **Free SSL certificate**
- ✅ **Automatic deployments from GitHub**

### Paid Plans (If Needed)
- **Teams**: $250/month - Private apps, more resources
- **Enterprise**: Custom pricing - SSO, SLA, dedicated support

**For StageCraft AI, the free tier is perfect!**

---

## Troubleshooting Deployment

### Issue: Dependencies fail to install
**Solution**: Check `requirements.txt` format
```
streamlit>=1.28.0
openai>=1.0.0
pillow>=10.0.0
requests>=2.31.0
```

### Issue: App crashes on startup
**Solution**: Check Streamlit logs in dashboard
- Look for import errors
- Verify all dependencies are listed

### Issue: Can't find repository
**Solution**: Ensure repository is public or Streamlit has access
- Go to GitHub settings
- Grant Streamlit OAuth app access

### Issue: App is slow
**Solution**: 
- Free tier has limited resources
- Consider caching with `@st.cache_data`
- Upgrade to paid plan for more resources

---

## Security Best Practices

### ✅ API Keys
- **Never hardcode API keys** in your code
- Users should enter their own OpenAI API keys
- Keys are stored in session state only (not persisted)

### ✅ Secrets Management (If Needed)
If you need to store secrets server-side:

1. Go to app settings in Streamlit dashboard
2. Click "Secrets"
3. Add secrets in TOML format:
```toml
[openai]
api_key = "sk-your-key-here"
```

4. Access in code:
```python
import streamlit as st
api_key = st.secrets["openai"]["api_key"]
```

---

## Monitoring & Analytics

### Built-in Streamlit Analytics
- View count
- User engagement
- Error rates
- Performance metrics

### Custom Analytics (Optional)
Add Google Analytics:
```python
# In app.py
st.markdown("""
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-XXXXXXXXXX');
</script>
""", unsafe_allow_html=True)
```

---

## Support Resources

### Streamlit Documentation
- **Deployment Guide**: https://docs.streamlit.io/streamlit-community-cloud
- **Troubleshooting**: https://docs.streamlit.io/knowledge-base
- **Community Forum**: https://discuss.streamlit.io/

### Your Repository
- **GitHub Repo**: https://github.com/MCMILLCM00/stagecraft-ai-virtual-staging
- **Issues**: Report bugs via GitHub Issues
- **Pull Requests**: Accept contributions

---

## Quick Reference

### Repository URL
```
https://github.com/MCMILLCM00/stagecraft-ai-virtual-staging
```

### Deploy Command
```
Repository: MCMILLCM00/stagecraft-ai-virtual-staging
Branch: main
Main file: app.py
```

### Expected Deployment Time
- **Initial deployment**: 2-3 minutes
- **Subsequent updates**: 1-2 minutes (automatic)

---

## Next Steps

1. **Deploy Now**: Visit https://share.streamlit.io/ and deploy your app
2. **Test Thoroughly**: Ensure all features work in production
3. **Share Your URL**: Start using StageCraft AI with clients!
4. **Monitor Performance**: Check analytics and user feedback
5. **Iterate**: Make improvements based on real-world usage

---

## 🎉 You're Ready to Deploy!

Your code is production-ready and waiting in GitHub. Just follow the steps above to get your permanent URL in minutes!

**Questions?** Refer to the main README.md or Streamlit documentation.

---

*Last Updated: January 1, 2026*
*Repository: https://github.com/MCMILLCM00/stagecraft-ai-virtual-staging*
