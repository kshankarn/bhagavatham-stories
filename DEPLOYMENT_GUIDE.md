# Bhagavatham Daily Stories Web App - Azure Deployment Guide

## Overview
This web application displays a different story from the Bhagavatham each day. The app is built with Python Flask and is ready to deploy to Azure App Service.

## What You Have
Your project contains:
- `app.py` - Main Flask application with 7 Bhagavatham stories
- `templates/index.html` - Beautiful HTML template with responsive design
- `requirements.txt` - Python dependencies

## Prerequisites
1. An active Azure subscription
2. Azure CLI installed on your computer
3. Python 3.8 or higher installed
4. Git installed (optional but recommended)

---

## Method 1: Deploy Using Azure Portal (Easiest for Beginners)

### Step 1: Test Locally First
1. Open PowerShell/Command Prompt in your project folder:
   ```
   cd "c:\Important_Files\Root\sankar\Enterprise Search\Endeca\Projects\2026\Dynamic Web App"
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   ```
   venv\Scripts\activate
   ```

4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

5. Run the app locally:
   ```
   python app.py
   ```

6. Open your browser and visit: `http://127.0.0.1:5000`
   - You should see today's Bhagavatham story!

7. Press `Ctrl+C` to stop the server when done testing

### Step 2: Prepare for Azure Deployment
Create a file named `startup.txt` in your project folder with this content:
```
gunicorn --bind=0.0.0.0 --timeout 600 app:app
```

### Step 3: Update requirements.txt
Add `gunicorn` to your requirements.txt:
```
Flask==3.0.0
Werkzeug==3.0.1
gunicorn==21.2.0
```

### Step 4: Create Azure Web App
1. Go to [Azure Portal](https://portal.azure.com)
2. Click **"Create a resource"**
3. Search for **"Web App"** and click **Create**
4. Fill in the details:
   - **Subscription**: Select your subscription
   - **Resource Group**: Create new (e.g., "bhagavatham-app-rg")
   - **Name**: Choose a unique name (e.g., "bhagavatham-stories-2026")
     - This will be your URL: `https://bhagavatham-stories-2026.azurewebsites.net`
   - **Publish**: Select **Code**
   - **Runtime stack**: Select **Python 3.11**
   - **Operating System**: Select **Linux**
   - **Region**: Choose closest to you (e.g., "East US")
   - **Pricing Plan**: Select **Free F1** (for testing) or **Basic B1** (for production)
5. Click **"Review + create"** then **"Create"**
6. Wait for deployment (1-2 minutes)

### Step 5: Deploy Your Code

#### Option A: Using VS Code (Recommended)
1. Install VS Code extension: **Azure App Service**
2. Sign in to Azure in VS Code
3. Right-click your project folder
4. Select **"Deploy to Web App"**
5. Choose your newly created web app
6. Confirm d.eployment

#### Option B: Using ZIP Deploy
1. Compress your entire project folder to a ZIP file:
   - Include: `app.py`, `requirements.txt`, `startup.txt`, `templates/` folder
   - Exclude: `venv/` folder, `__pycache__/` folders
2. In Azure Portal, go to your Web App
3. Click **"Deployment Center"** in the left menu
4. Click **"FTPS credentials"** tab, note the credentials
5. Use an FTP client or Azure CLI to upload

#### Option C: Using Local Git
1. In Azure Portal, go to your Web App
2. Click **"Deployment Center"**
3. Choose **"Local Git"** as source
4. Click **"Save"**
5. Copy the **Git Clone URI**
6. In your project folder:
   ```powershell
   git init
   git add .
   git commit -m "Initial commit"
   git remote add azure <your-git-clone-uri>
   git push azure master
   ```

### Step 6: Configure the App
1. Go to your Web App in Azure Portal
2. Click **"Configuration"** in the left menu
3. Under **"General settings"** tab:
   - **Startup Command**: Enter `gunicorn --bind=0.0.0.0 --timeout 600 app:app`
4. Click **"Save"** at the top
5. The app will restart automatically

### Step 7: Access Your App
1. In Azure Portal, go to your Web App overview
2. Click the **URL** (e.g., `https://bhagavatham-stories-2026.azurewebsites.net`)
3. Your app should now be live!

---

## Method 2: Deploy Using Azure CLI (For Advanced Users)

### Prerequisites
Install Azure CLI: https://docs.microsoft.com/cli/azure/install-azure-cli

### Steps:

1. **Login to Azure:**
   ```powershell
   az login
   ```

2. **Create a resource group:**
   ```powershell
   az group create --name bhagavatham-app-rg --location eastus
   ```

3. **Create an App Service plan:**
   ```powershell
   az appservice plan create --name bhagavatham-plan --resource-group bhagavatham-app-rg --sku B1 --is-linux
   ```

4. **Create the web app:**
   ```powershell
   az webapp create --resource-group bhagavatham-app-rg --plan bhagavatham-plan --name bhagavatham-stories-2026 --runtime "PYTHON:3.11"
   ```

5. **Configure startup command:**
   ```powershell
   az webapp config set --resource-group bhagavatham-app-rg --name bhagavatham-stories-2026 --startup-file "gunicorn --bind=0.0.0.0 --timeout 600 app:app"
   ```

6. **Deploy using ZIP:**
   First, create a ZIP file of your project (excluding venv folder), then:
   ```powershell
   az webapp deployment source config-zip --resource-group bhagavatham-app-rg --name bhagavatham-stories-2026 --src "path-to-your-zip-file.zip"
   ```

7. **Browse your app:**
   ```powershell
   az webapp browse --name bhagavatham-stories-2026 --resource-group bhagavatham-app-rg
   ```

---

## Method 3: Deploy Using GitHub Actions (CI/CD)

### Step 1: Push Code to GitHub
1. Create a new repository on GitHub
2. In your project folder:
   ```powershell
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

### Step 2: Enable GitHub Deployment
1. In Azure Portal, go to your Web App
2. Click **"Deployment Center"**
3. Select **"GitHub"** as source
4. Authorize Azure to access your GitHub
5. Select your repository and branch
6. Click **"Save"**
7. Azure will automatically create a GitHub Actions workflow
8. Every time you push to the repository, the app will automatically deploy!

---

## Troubleshooting

### Issue: App shows "Application Error"
**Solution:** 
- Check Application Logs in Azure Portal → Web App → **"Log stream"**
- Verify startup command is correct
- Ensure requirements.txt includes all dependencies

### Issue: Stories not rotating daily
**Solution:**
- The app uses UTC time by default
- Stories change at midnight UTC
- To change timezone, add configuration in app.py

### Issue: Deployment takes too long
**Solution:**
- First deployment might take 3-5 minutes (installing dependencies)
- Subsequent deployments are faster
- Check deployment logs in Azure Portal

### Issue: App crashes after deployment
**Solution:**
- Check Python version matches (3.11)
- Verify requirements.txt is in root folder
- Check Application Logs for error details

---

## Cost Information

### Free Tier (F1)
- **Cost**: FREE
- **Limitations**: 
  - 60 CPU minutes/day
  - 1 GB disk space
  - No custom domain
  - App sleeps after 20 minutes of inactivity
- **Best for**: Testing and personal use

### Basic Tier (B1)
- **Cost**: ~$13/month
- **Benefits**:
  - Always on (no sleeping)
  - Custom domains
  - 1.75 GB RAM
  - 10 GB storage
- **Best for**: Production use

---

## Customization Ideas

### Add More Stories
Edit `app.py` and add more story dictionaries to the `BHAGAVATHAM_STORIES` list.

### Change Color Scheme
Edit `templates/index.html` and modify the CSS gradients in the `<style>` section.

### Add Database
Integrate Azure Cosmos DB or Azure SQL to store stories dynamically.

### Add Email Subscriptions
Use Azure Communication Services to send daily story emails.

### Add Audio
Convert stories to audio using Azure Cognitive Services Text-to-Speech.

---

## Support & Resources

- **Azure Documentation**: https://docs.microsoft.com/azure/app-service/
- **Flask Documentation**: https://flask.palletsprojects.com/
- **Azure Free Account**: https://azure.microsoft.com/free/
- **Azure App Service Pricing**: https://azure.microsoft.com/pricing/details/app-service/

---

## Project Structure
```
Dynamic Web App/
├── app.py                 # Main Flask application
├── templates/
│   └── index.html        # HTML template
├── requirements.txt      # Python dependencies
├── startup.txt          # Azure startup command
└── DEPLOYMENT_GUIDE.md  # This file
```

---

## Quick Start Checklist
- [ ] Test app locally (`python app.py`)
- [ ] Create Azure Web App in Portal
- [ ] Update requirements.txt to include gunicorn
- [ ] Deploy code using VS Code or CLI
- [ ] Configure startup command in Azure
- [ ] Visit your app URL
- [ ] Share with friends and family!

---

**Congratulations!** Your Bhagavatham Stories app is now live on Azure! 🎉

Visit your app daily to read inspiring stories from this sacred scripture.

**Hare Krishna! 🙏**
