# 🚀 Deployment Guide - Indian Stock Sentiment Analysis App

This guide covers multiple deployment options for your application.

## 📋 Pre-Deployment Checklist

- [ ] Test the application locally
- [ ] Get API keys for news sources
- [ ] Choose a deployment platform
- [ ] Set up domain name (optional)
- [ ] Configure environment variables
- [ ] Set up database (PostgreSQL recommended for production)
- [ ] Configure monitoring and logging

---

## Option 1: Docker Deployment (Recommended)

### Prerequisites
- Docker and Docker Compose installed
- Domain name (optional)

### Steps

1. **Clone or navigate to your project**
```bash
cd indian-stock-sentiment-app
```

2. **Create .env file**
```bash
cp .env.example .env
# Edit .env with your API keys
```

3. **Build and run with Docker Compose**
```bash
docker-compose up -d
```

4. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

5. **View logs**
```bash
docker-compose logs -f
```

6. **Stop the application**
```bash
docker-compose down
```

---

## Option 2: Deploy to Heroku

### Backend Deployment

1. **Install Heroku CLI**
```bash
curl https://cli-assets.heroku.com/install.sh | sh
```

2. **Login to Heroku**
```bash
heroku login
```

3. **Create Heroku app**
```bash
cd backend
heroku create your-app-name-backend
```

4. **Add Procfile** (already created)
```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

5. **Set environment variables**
```bash
heroku config:set NEWS_API_KEY=your_key
heroku config:set FINNHUB_API_KEY=your_key
```

6. **Deploy**
```bash
git init
git add .
git commit -m "Initial commit"
heroku git:remote -a your-app-name-backend
git push heroku main
```

7. **Open your app**
```bash
heroku open
```

### Frontend Deployment

**Option A: Netlify**

1. **Build the React app**
```bash
cd frontend
npm run build
```

2. **Install Netlify CLI**
```bash
npm install -g netlify-cli
```

3. **Deploy**
```bash
netlify deploy --prod --dir=build
```

4. **Update API URL**
Edit `src/App.jsx` to point to your Heroku backend:
```javascript
const API_BASE = 'https://your-app-name-backend.herokuapp.com';
```

**Option B: Vercel**

1. **Install Vercel CLI**
```bash
npm install -g vercel
```

2. **Deploy**
```bash
cd frontend
vercel --prod
```

---

## Option 3: Deploy to AWS

### Backend on AWS Elastic Beanstalk

1. **Install EB CLI**
```bash
pip install awsebcli
```

2. **Initialize EB application**
```bash
cd backend
eb init -p python-3.11 stock-sentiment-backend
```

3. **Create environment**
```bash
eb create stock-sentiment-prod
```

4. **Set environment variables**
```bash
eb setenv NEWS_API_KEY=your_key FINNHUB_API_KEY=your_key
```

5. **Deploy**
```bash
eb deploy
```

6. **Open application**
```bash
eb open
```

### Frontend on AWS S3 + CloudFront

1. **Build React app**
```bash
cd frontend
npm run build
```

2. **Create S3 bucket**
```bash
aws s3 mb s3://your-bucket-name
```

3. **Upload build files**
```bash
aws s3 sync build/ s3://your-bucket-name
```

4. **Configure bucket for website hosting**
```bash
aws s3 website s3://your-bucket-name --index-document index.html
```

5. **Create CloudFront distribution** (via AWS Console)
- Origin: Your S3 bucket
- Enable HTTPS
- Add custom domain

### Database on AWS RDS

1. **Create PostgreSQL instance**
```bash
aws rds create-db-instance \
  --db-instance-identifier stock-sentiment-db \
  --db-instance-class db.t3.micro \
  --engine postgres \
  --master-username admin \
  --master-user-password yourpassword \
  --allocated-storage 20
```

2. **Update backend with database URL**
```python
DATABASE_URL = os.getenv('DATABASE_URL')
```

---

## Option 4: Deploy to Google Cloud

### Backend on Cloud Run

1. **Install Google Cloud SDK**
```bash
curl https://sdk.cloud.google.com | bash
```

2. **Authenticate**
```bash
gcloud auth login
gcloud config set project YOUR_PROJECT_ID
```

3. **Build and push Docker image**
```bash
cd backend
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/stock-sentiment-backend
```

4. **Deploy to Cloud Run**
```bash
gcloud run deploy stock-sentiment-backend \
  --image gcr.io/YOUR_PROJECT_ID/stock-sentiment-backend \
  --platform managed \
  --region asia-south1 \
  --allow-unauthenticated
```

5. **Set environment variables**
```bash
gcloud run services update stock-sentiment-backend \
  --set-env-vars NEWS_API_KEY=your_key
```

### Frontend on Firebase Hosting

1. **Install Firebase CLI**
```bash
npm install -g firebase-tools
```

2. **Login and initialize**
```bash
firebase login
cd frontend
firebase init hosting
```

3. **Build and deploy**
```bash
npm run build
firebase deploy
```

---

## Option 5: Deploy to DigitalOcean

### Using App Platform

1. **Create account** at digitalocean.com

2. **Connect GitHub repository**
- Go to App Platform
- Connect your GitHub repo
- Select branch

3. **Configure components**

**Backend:**
- Type: Web Service
- Build Command: `pip install -r requirements.txt`
- Run Command: `uvicorn main:app --host 0.0.0.0 --port 8080`
- Port: 8080

**Frontend:**
- Type: Static Site
- Build Command: `npm run build`
- Output Directory: `build`

4. **Add environment variables**
- Add all API keys in the environment section

5. **Deploy**
- Click "Deploy"
- Wait for build and deployment

### Using Droplet (VPS)

1. **Create Ubuntu droplet**

2. **SSH into droplet**
```bash
ssh root@your_droplet_ip
```

3. **Install dependencies**
```bash
apt update
apt install -y python3-pip nodejs npm nginx
```

4. **Clone your repository**
```bash
git clone your_repo_url
cd indian-stock-sentiment-app
```

5. **Set up backend**
```bash
cd backend
pip3 install -r requirements.txt
```

6. **Create systemd service**
```bash
sudo nano /etc/systemd/system/stock-sentiment.service
```

Add:
```ini
[Unit]
Description=Stock Sentiment Backend
After=network.target

[Service]
User=root
WorkingDirectory=/root/indian-stock-sentiment-app/backend
ExecStart=/usr/local/bin/uvicorn main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

7. **Start service**
```bash
sudo systemctl start stock-sentiment
sudo systemctl enable stock-sentiment
```

8. **Set up frontend with Nginx**
```bash
cd ../frontend
npm install
npm run build
sudo cp -r build/* /var/www/html/
```

9. **Configure Nginx**
```bash
sudo nano /etc/nginx/sites-available/default
```

Add:
```nginx
server {
    listen 80;
    server_name your_domain.com;

    location / {
        root /var/www/html;
        try_files $uri /index.html;
    }

    location /api {
        proxy_pass http://localhost:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }
}
```

10. **Restart Nginx**
```bash
sudo systemctl restart nginx
```

---

## Option 6: Deploy to Railway

1. **Visit railway.app** and sign up

2. **Create new project**
- Click "New Project"
- Select "Deploy from GitHub repo"
- Connect your repository

3. **Add services**
- Add backend service
- Add frontend service

4. **Configure backend**
- Root Directory: `backend`
- Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Add environment variables

5. **Configure frontend**
- Root Directory: `frontend`
- Build Command: `npm install && npm run build`
- Start Command: `npx serve -s build`

6. **Deploy**
- Railway will automatically deploy on push

---

## 🔒 Security Best Practices

### 1. Environment Variables
Never commit API keys to Git:
```bash
echo ".env" >> .gitignore
```

### 2. CORS Configuration
Update CORS in production:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
```

### 3. Rate Limiting
Add rate limiting:
```python
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.get("/sentiment/{stock}")
@limiter.limit("100/hour")
async def get_stock_sentiment(request: Request, stock: str):
    # Your code
```

### 4. HTTPS
Always use HTTPS in production:
- Let's Encrypt for free SSL certificates
- Cloudflare for DDoS protection

### 5. Database Security
- Use strong passwords
- Enable SSL connections
- Regular backups
- Limit database access

---

## 📊 Monitoring and Logging

### Set up Sentry for Error Tracking

1. **Install Sentry**
```bash
pip install sentry-sdk
```

2. **Configure in main.py**
```python
import sentry_sdk
from sentry_sdk.integrations.asgi import SentryAsgiMiddleware

sentry_sdk.init(
    dsn="your-sentry-dsn",
    traces_sample_rate=1.0,
)

app.add_middleware(SentryAsgiMiddleware)
```

### Set up Application Logging

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
```

### Health Check Endpoint

```python
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }
```

---

## 🔄 CI/CD Pipeline

### GitHub Actions Example

Create `.github/workflows/deploy.yml`:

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
    
    - name: Deploy Backend
      run: |
        # Your deployment commands
        
    - name: Deploy Frontend
      run: |
        # Your deployment commands
        
    - name: Run Tests
      run: |
        cd backend
        pytest
```

---

## 💰 Cost Estimation

### Free Tier Options
- **Heroku**: 550-1000 dyno hours/month (free)
- **Netlify**: 100GB bandwidth (free)
- **Vercel**: Unlimited deployments (free)
- **Railway**: $5 credit/month (free)

### Paid Options
- **AWS**: ~$20-50/month (t3.micro, RDS, S3)
- **DigitalOcean**: $6-12/month (droplet)
- **Google Cloud**: ~$30-60/month (Cloud Run, Cloud SQL)

---

## 🆘 Troubleshooting

### Common Issues

1. **CORS errors**
   - Check `allow_origins` in backend
   - Ensure frontend uses correct API URL

2. **Database connection failed**
   - Verify database credentials
   - Check security group/firewall rules

3. **Build failures**
   - Check Node.js/Python versions
   - Verify all dependencies in requirements.txt/package.json

4. **High memory usage**
   - Implement pagination
   - Add caching layer (Redis)
   - Optimize database queries

---

## 📞 Support

For deployment issues:
1. Check application logs
2. Review platform-specific documentation
3. Open a GitHub issue

---

## ✅ Post-Deployment Checklist

- [ ] Application is accessible via URL
- [ ] API endpoints are working
- [ ] News data is being fetched
- [ ] Sentiment analysis is functioning
- [ ] Database is connected (if using)
- [ ] Environment variables are set
- [ ] HTTPS is enabled
- [ ] Monitoring is configured
- [ ] Backups are scheduled
- [ ] Domain is configured (if using)

---

**🎉 Congratulations! Your Indian Stock Sentiment Analysis app is now deployed!**
