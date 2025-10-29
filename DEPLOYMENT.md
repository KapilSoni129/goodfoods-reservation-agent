# 🚀 Deploying GoodFoods Reservation Agent to Streamlit Cloud

This guide will help you deploy your reservation agent to Streamlit Cloud for free!

## Prerequisites

1. A GitHub account
2. Your Sarvam AI API key
3. Git installed on your computer

## Step 1: Prepare Your Repository

### 1.1 Initialize Git (if not already done)

```bash
cd /Users/fci/reservation_agent
git init
```

### 1.2 Add all files to Git

```bash
git add .
git commit -m "Initial commit - GoodFoods Reservation Agent"
```

### 1.3 Create a GitHub Repository

1. Go to https://github.com/new
2. Name your repository (e.g., `goodfoods-reservation-agent`)
3. Choose **Public** or **Private**
4. **DO NOT** initialize with README
5. Click "Create repository"

### 1.4 Push to GitHub

Replace `YOUR_USERNAME` and `YOUR_REPO_NAME` with your GitHub details:

```bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

## Step 2: Deploy to Streamlit Cloud

### 2.1 Sign up for Streamlit Cloud

1. Go to https://share.streamlit.io/
2. Click **Sign up** or **Sign in**
3. Sign in with your GitHub account

### 2.2 Deploy Your App

1. Click **New app** button
2. Select your repository from the dropdown
3. Set the following:
   - **Branch**: `main`
   - **Main file path**: `app.py`
4. Click **Advanced settings...**

### 2.3 Add Secrets (API Key)

In the **Secrets** section, add your Sarvam AI API key:

```toml
SARVAM_API_KEY = "your_sarvam_api_key_here"
```

⚠️ **IMPORTANT**: Replace `your_sarvam_api_key_here` with your actual API key!

### 2.4 Deploy!

1. Click **Deploy!**
2. Wait 2-3 minutes for deployment to complete
3. Your app will be live at: `https://share.streamlit.io/YOUR_USERNAME/YOUR_REPO_NAME/main/app.py`

## Step 3: Testing Your Deployed App

1. Open your app URL
2. Try making a reservation:
   - "I want to book a table for 4 people"
   - Provide the requested information
   - Test the full reservation flow

## Troubleshooting

### App won't start?
- Check the logs in Streamlit Cloud dashboard
- Verify all files are committed to GitHub
- Check that `requirements.txt` is correct

### API errors?
- Verify your API key in Secrets is correct
- Make sure there are no extra spaces in the secret

### CSV loading errors?
- Ensure `data/restaurants.csv` is committed to GitHub
- Check file path is correct

## Updating Your App

To update your deployed app:

```bash
# Make your changes
git add .
git commit -m "Description of changes"
git push
```

Streamlit Cloud will automatically redeploy your app within a few minutes!

## Custom Domain (Optional)

Once deployed, you can:
1. Go to your app settings in Streamlit Cloud
2. Configure a custom domain if desired
3. Share your app URL with users!

## Local Development

To run locally:

```bash
# Activate virtual environment
source venv/bin/activate  # Mac/Linux
# or
venv\Scripts\activate  # Windows

# Create .env file with your API key
echo "SARVAM_API_KEY=your_api_key_here" > .env

# Run the app
streamlit run app.py
```

## Security Notes

- ✅ Never commit your `.env` file (it's in `.gitignore`)
- ✅ Always use Streamlit Secrets for sensitive data in production
- ✅ Keep your API keys secure

---

🎉 **Congratulations!** Your reservation agent is now live on Streamlit Cloud!

For more help, visit: https://docs.streamlit.io/streamlit-community-cloud

