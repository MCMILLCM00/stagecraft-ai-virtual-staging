# 🚀 StageCraft AI - Deployment Guide

This guide covers various deployment options for StageCraft AI.

---

## 🖥️ Local Deployment

### Quick Start
```bash
cd stagecraft-ai
./run.sh
```

### Manual Start
```bash
cd stagecraft-ai
source venv/bin/activate
streamlit run app.py
```

The app will be available at `http://localhost:8501`

---

## ☁️ Cloud Deployment Options

### 1. Streamlit Cloud (Recommended for Quick Deploy)

**Pros**: Free, easy, automatic updates
**Cons**: Public by default, limited resources

**Steps**:
1. Push code to GitHub repository
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub account
4. Select repository and branch
5. Set `app.py` as main file
6. Deploy!

**Environment Variables**:
- Users will enter their own API keys (no server-side storage needed)

---

### 2. Heroku

**Pros**: Easy scaling, add-ons available
**Cons**: Paid plans for production use

**Required Files**:

**Procfile**:
```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

**runtime.txt**:
```
python-3.11.0
```

**Deploy Commands**:
```bash
heroku create stagecraft-ai
git push heroku main
heroku open
```

---

### 3. AWS EC2

**Pros**: Full control, scalable
**Cons**: Requires server management

**Steps**:

1. **Launch EC2 Instance** (Ubuntu 22.04)
2. **Install Dependencies**:
   ```bash
   sudo apt update
   sudo apt install python3.11 python3.11-venv
   ```

3. **Upload Project**:
   ```bash
   scp -r stagecraft-ai ubuntu@your-ec2-ip:~/
   ```

4. **Setup Application**:
   ```bash
   cd stagecraft-ai
   python3.11 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

5. **Run with PM2** (process manager):
   ```bash
   npm install -g pm2
   pm2 start "streamlit run app.py" --name stagecraft-ai
   pm2 save
   pm2 startup
   ```

6. **Setup Nginx** (reverse proxy):
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;
       
       location / {
           proxy_pass http://localhost:8501;
           proxy_http_version 1.1;
           proxy_set_header Upgrade $http_upgrade;
           proxy_set_header Connection "upgrade";
           proxy_set_header Host $host;
       }
   }
   ```

---

### 4. Docker Deployment

**Pros**: Consistent environment, easy to scale
**Cons**: Requires Docker knowledge

**Dockerfile**:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

**Build and Run**:
```bash
docker build -t stagecraft-ai .
docker run -p 8501:8501 stagecraft-ai
```

**Docker Compose** (docker-compose.yml):
```yaml
version: '3.8'
services:
  stagecraft-ai:
    build: .
    ports:
      - "8501:8501"
    restart: unless-stopped
```

---

### 5. Google Cloud Run

**Pros**: Serverless, auto-scaling, pay-per-use
**Cons**: Cold start times

**Steps**:

1. **Create Dockerfile** (see above)

2. **Build and Push**:
   ```bash
   gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/stagecraft-ai
   ```

3. **Deploy**:
   ```bash
   gcloud run deploy stagecraft-ai \
     --image gcr.io/YOUR_PROJECT_ID/stagecraft-ai \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated
   ```

---

## 🔒 Security Considerations

### Production Checklist

- [ ] Use HTTPS (SSL certificate)
- [ ] Implement rate limiting
- [ ] Add user authentication (if needed)
- [ ] Monitor API usage and costs
- [ ] Set up error logging
- [ ] Configure backup strategy
- [ ] Implement CORS policies
- [ ] Use environment variables for sensitive data

### Streamlit Configuration

Create `.streamlit/config.toml`:
```toml
[server]
headless = true
port = 8501
enableCORS = false
enableXsrfProtection = true

[browser]
gatherUsageStats = false

[theme]
primaryColor = "#E8B923"
backgroundColor = "#F8F9FA"
secondaryBackgroundColor = "#FFFFFF"
textColor = "#2C3E50"
```

---

## 📊 Monitoring & Logging

### Application Monitoring

**Recommended Tools**:
- **Uptime Monitoring**: UptimeRobot, Pingdom
- **Error Tracking**: Sentry
- **Analytics**: Google Analytics, Mixpanel
- **Performance**: New Relic, DataDog

### Log Management

**Setup Logging**:
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('stagecraft-ai.log'),
        logging.StreamHandler()
    ]
)
```

---

## 🔄 CI/CD Pipeline

### GitHub Actions Example

**.github/workflows/deploy.yml**:
```yaml
name: Deploy to Production

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      
      - name: Run tests
        run: |
          python -m pytest tests/
      
      - name: Deploy to Streamlit Cloud
        run: |
          # Add deployment commands here
```

---

## 💰 Cost Estimation

### Monthly Cost Breakdown (Example)

| Service | Option | Estimated Cost |
|---------|--------|----------------|
| **Hosting** | Streamlit Cloud | $0 (Free tier) |
| **Hosting** | Heroku Hobby | $7/month |
| **Hosting** | AWS EC2 t3.small | $15/month |
| **OpenAI API** | Per user usage | Variable |
| **Domain** | .com domain | $12/year |
| **SSL** | Let's Encrypt | Free |

**Note**: OpenAI costs depend on usage. Estimate $0.04-0.08 per image generated.

---

## 🧪 Pre-Deployment Testing

### Testing Checklist

```bash
# 1. Test local deployment
streamlit run app.py

# 2. Test with sample images
# Upload various room photos and verify results

# 3. Test error handling
# Try without API key
# Try with invalid API key
# Try with unsupported file types

# 4. Test performance
# Monitor generation times
# Check memory usage

# 5. Test on different browsers
# Chrome, Firefox, Safari, Edge
```

---

## 📱 Mobile Optimization

Streamlit is mobile-responsive by default, but consider:

- Test on various screen sizes
- Ensure buttons are touch-friendly
- Verify image display on mobile
- Check file upload on mobile devices

---

## 🆘 Troubleshooting Deployment

### Common Issues

**Issue**: Port already in use
```bash
# Solution: Kill process on port 8501
lsof -ti:8501 | xargs kill -9
```

**Issue**: Module not found
```bash
# Solution: Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**Issue**: Permission denied
```bash
# Solution: Fix permissions
chmod +x run.sh
```

**Issue**: Streamlit not accessible externally
```bash
# Solution: Bind to all interfaces
streamlit run app.py --server.address=0.0.0.0
```

---

## 📈 Scaling Considerations

### For High Traffic

1. **Load Balancing**: Use nginx or AWS ELB
2. **Caching**: Implement Redis for session management
3. **CDN**: Use CloudFlare for static assets
4. **Database**: Add PostgreSQL for user data (if needed)
5. **Queue System**: Use Celery for background processing

---

## ✅ Post-Deployment Checklist

- [ ] Application accessible via public URL
- [ ] HTTPS enabled
- [ ] Error logging configured
- [ ] Monitoring set up
- [ ] Backup strategy in place
- [ ] Documentation updated
- [ ] Team trained on deployment process
- [ ] Rollback plan documented

---

## 🎯 Next Steps After Deployment

1. **Monitor Usage**: Track user engagement and API costs
2. **Gather Feedback**: Collect user feedback for improvements
3. **Optimize Performance**: Identify and fix bottlenecks
4. **Plan Updates**: Schedule regular maintenance and updates
5. **Scale as Needed**: Adjust resources based on demand

---

**Ready to deploy? Choose your platform and follow the guide above!** 🚀

*For questions or issues, refer to the main README.md or contact support.*
