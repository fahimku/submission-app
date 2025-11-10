# Frontend - User Submission Form

A beautiful, modern React form for collecting user information (Name and Age).

## 🚀 Local Development

```bash
# Install dependencies
pnpm install

# Run development server
pnpm dev
```

Visit `http://localhost:5173` to see the form.

## 📦 Build for Production

```bash
pnpm build
```

This creates a `dist` folder ready for deployment.

## ☁️ Deploy to Cloudflare Pages

### Option 1: Via Cloudflare Dashboard (Recommended)

1. Push your code to GitHub
2. Go to [Cloudflare Dashboard](https://dash.cloudflare.com/)
3. Navigate to **Workers & Pages** → **Create application** → **Pages** → **Connect to Git**
4. Select your repository
5. Configure build settings:
   - **Build command**: `pnpm build`
   - **Build output directory**: `dist`
   - **Root directory**: `frontend`
6. Add environment variable:
   - **Variable name**: `VITE_API_URL`
   - **Value**: Your PythonAnywhere API URL (e.g., `https://yourusername.pythonanywhere.com/api/submit`)
7. Click **Save and Deploy**

### Option 2: Via Wrangler CLI

```bash
# Install Wrangler
pnpm install -g wrangler

# Login to Cloudflare
wrangler login

# Deploy
pnpm build
wrangler pages publish dist --project-name=submission-form
```

## 🔧 Environment Variables

Create a `.env` file in the frontend directory:

```
VITE_API_URL=http://localhost:5000/api/submit
```

For production, set this to your PythonAnywhere API URL.

## 🎨 Features

- ✨ Beautiful gradient UI
- 📱 Fully responsive design
- ⚡ Fast loading with Vite
- 🎯 Form validation
- 💫 Smooth animations
- 🔄 Loading states
- ✅ Success/Error feedback

