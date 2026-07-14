# 🛍️ Darshan Mart — Advanced E-Commerce Platform

A full-featured, Amazon/Flipkart-style online shopping platform built with **Python, Django, and MySQL**.
Sells groceries and general merchandise, supports multiple sellers, integrated Razorpay & Stripe payments,
buyer/seller/admin panels — built as an advanced final-year level project.

**Built by:** Darshan RS — 7th Semester B.E Student, EEE, GMIT (Ragibommanahalli Village, Malavalli Taluk, Mandya)

---

## ✨ Features

- **Home page** with hero banner, category grid, featured products, grocery section, deals, new arrivals
- **Buyer features:** browse/search/filter products, product detail with reviews & ratings, wishlist,
  cart, multi-address checkout, order tracking, order cancellation, profile management
- **Become a Seller flow:** any buyer can register a shop, get a seller dashboard with sales stats,
  add/edit/delete products, view orders for their products
- **Admin Panel:** full Django admin — manage users, approve sellers, manage categories/products/orders,
  update order status
- **Payments:** Razorpay (UPI/Cards/Netbanking) and Stripe (international cards), plus Cash on Delivery
- **About page** with builder information
- Fully responsive, custom-designed UI (Bootstrap 5 + custom CSS, no generic template look)

---

## 🧰 Tech Stack

- **Backend:** Python 3.12, Django 5.2
- **Database:** MySQL (via MySQL Workbench) — using the pure-Python PyMySQL driver (no compiler/build tools needed on Windows)
- **Frontend:** Django Templates, Bootstrap 5, Bootstrap Icons, custom CSS
- **Payments:** Razorpay SDK, Stripe SDK
- **Editor:** VS Code

---

## 📁 Project Structure

```
darshanmart/
├── darshanmart/       # Project settings, root urls
├── accounts/          # Custom User model, login/signup/profile/address
├── store/             # Categories, Products, Reviews, Wishlist
├── cart/              # Shopping cart
├── orders/            # Checkout, orders, order tracking
├── sellers/           # Seller registration + seller dashboard
├── payments/          # Razorpay & Stripe integration
├── core/               # Home page, About page, Contact page
├── templates/          # Base template, home page
├── static/css/style.css
├── media/               # Uploaded images (products, profile pics)
├── requirements.txt
├── .env.example
└── manage.py
```

---

## 🚀 Setup & Run Instructions (Windows + VS Code)

### Step 1 — Install prerequisites
1. Install **Python 3.12** from python.org (check "Add to PATH" during install)
2. Install **MySQL Workbench** + **MySQL Server** from mysql.com
3. Install **VS Code**

### Step 2 — Open project & create virtual environment
Open the project folder in VS Code, then open a terminal (`` Ctrl+` ``) and run:

```bash
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` appear in your terminal prompt.

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Create the MySQL database
Open **MySQL Workbench**, connect to your local server, and run:

```sql
CREATE DATABASE darshanmart_db CHARACTER SET utf8mb4;
```

### Step 5 — Configure environment variables
Copy `.env.example` to a new file named `.env` in the project root, then edit it:

```
SECRET_KEY=any-long-random-string-here
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

DB_NAME=darshanmart_db
DB_USER=root
DB_PASSWORD=your_actual_mysql_password
DB_HOST=127.0.0.1
DB_PORT=3306

RAZORPAY_KEY_ID=rzp_test_xxxxxxxxxxxx
RAZORPAY_KEY_SECRET=your_test_secret
STRIPE_PUBLISHABLE_KEY=pk_test_xxxxxxxxxxxx
STRIPE_SECRET_KEY=sk_test_xxxxxxxxxxxx
```

> Get free Razorpay test keys at https://dashboard.razorpay.com/app/keys (switch to Test Mode)
> Get free Stripe test keys at https://dashboard.stripe.com/test/apikeys
> You can leave the payment keys as placeholders if you only want to test Cash on Delivery for now.

### Step 6 — Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 7 — Create an admin (superuser) account

```bash
python manage.py createsuperuser
```
Follow the prompts to set a username, email, and password.

### Step 8 — (Optional) Load demo data
This creates a demo seller + demo categories + demo products so your store isn't empty:

```bash
python manage.py seed_data
```
Demo seller login: `demo_seller` / `DemoSeller@123`

### Step 9 — Run the development server

```bash
python manage.py runserver
```

Open your browser to **http://127.0.0.1:8000/**

- Shop front: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/
- Become a seller: http://127.0.0.1:8000/seller/register/

---

## 🧪 Quick Test Checklist

1. Sign up as a buyer at `/accounts/signup/`
2. Browse products, add to cart, add a delivery address, checkout with "Cash on Delivery"
3. Log in to `/admin/` with your superuser account → add Categories & Products (or run `seed_data`)
4. Sign up as a seller (choose "Seller" role at signup, or use "Become a Seller" from any account) →
   fill shop details → add products from the Seller Dashboard
5. To test Razorpay/Stripe, add real test API keys to `.env` and choose those payment options at checkout
   (Razorpay test card: `4111 1111 1111 1111`, any future expiry, any CVV)

---

## 🌍 Making the App Accessible to Everyone (Deployment Guide)

Right now the app only runs on your own PC (`127.0.0.1`). To make it live on the internet for anyone to
visit, you need to **host** it. Here's the simplest free path using **Render** (web host) + **PlanetScale
or Railway MySQL** (cloud database) — no credit card needed for the basics.

### Option A: Render + Railway MySQL (recommended, free tier available)

**1. Push your project to GitHub**
```bash
git init
git add .
git commit -m "Darshan Mart - initial commit"
```
Create a new repository on https://github.com/new (use your account: `drs546510-bit`), then:
```bash
git remote add origin https://github.com/drs546510-bit/darshanmart.git
git branch -M main
git push -u origin main
```
> Make sure `.env` is in `.gitignore` — never upload real secret keys to GitHub!

**2. Create a cloud MySQL database**
- Go to https://railway.app → New Project → Provision MySQL
- Copy the connection details (host, port, user, password, database name) it gives you

**3. Deploy the web app on Render**
- Go to https://render.com → New → Web Service → connect your GitHub repo
- Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
- Start command: `gunicorn darshanmart.wsgi:application`
- Add Environment Variables (same names as your `.env` file) using the Railway MySQL details, plus:
  - `DEBUG=False`
  - `ALLOWED_HOSTS=your-app-name.onrender.com`
  - `CSRF_TRUSTED_ORIGINS=https://your-app-name.onrender.com`
- Click **Deploy**

**4. Add Whitenoise for static files (already in requirements.txt)**
Add this line to `MIDDLEWARE` in `settings.py`, right after `SecurityMiddleware`:
```python
'whitenoise.middleware.WhiteNoiseMiddleware',
```
And add below `STATIC_ROOT`:
```python
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
```

**5. Once deployed**, your app is live at `https://your-app-name.onrender.com` — anyone in the world can
visit it, sign up, shop, and sellers can register. Share that link with friends, on your resume, or with
recruiters!

### Option B: PythonAnywhere (simpler, good for college demos)
1. Sign up free at https://www.pythonanywhere.com
2. Upload your project (or clone from GitHub) via their Bash console
3. Create a MySQL database from their **Databases** tab (they provide free MySQL hosting directly)
4. Set up a Web App (Manual Configuration → Django) pointing to your project
5. Update `.env`/settings with the MySQL credentials PythonAnywhere gives you
6. Reload the web app — it's live at `https://yourusername.pythonanywhere.com`

### Important production checklist before going live
- [ ] Set `DEBUG=False`
- [ ] Set a strong random `SECRET_KEY`
- [ ] Use real Razorpay/Stripe **live** keys only when ready to accept real payments (use test keys until then)
- [ ] Set `ALLOWED_HOSTS` to your real domain
- [ ] Never commit `.env` to GitHub (already covered by `.gitignore`)

---

## 🔑 Default Test Accounts (after running `seed_data`)

| Role   | Username      | Password           |
|--------|---------------|---------------------|
| Admin  | (yours, from `createsuperuser`) | (yours) |
| Seller | demo_seller   | DemoSeller@123      |

---

## 📌 Notes

- Product thumbnails uploaded by sellers are stored in `/media/products/`
- The delivery charge is free above ₹499, otherwise ₹40 (edit in `orders/views.py` → `checkout`)
- Add more categories/icons via `/admin/store/category/` (icon field uses Bootstrap Icon class names,
  e.g. `bi-basket2-fill`, `bi-phone`, browse more at https://icons.getbootstrap.com)
