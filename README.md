# The Royal Furniture Store — Static Shopping Experience

This repository contains a polished, responsive static website built with HTML, CSS and JavaScript. It mirrors the design called "Final: Gallery & Heritage" and extends it into a small shopping experience with product admin (localStorage), cart, and checkout flow wired to Netlify Forms.

Key features
- Responsive, luxury-themed UI closely matching the canvas design.
- Admin UI (`admin.html`) to add products (stored in localStorage). Images are stored as Base64 when uploaded.
- Product listing, product modal, cart drawer, and checkout flow.
- Contact form and order form wired for Netlify Forms.

Important: Contact notifications
- The contact form and orders are submitted to Netlify Forms. To receive email notifications at `nghodekar863@gmail.com`, after deploying to Netlify, go to Site settings → Forms → Notifications and add this email. Netlify will send notifications when a new submission arrives.

How to use locally
1. Open `index.html` in a browser. (No server required for static testing.)
2. Open `admin.html` to add products. Products are stored in browser localStorage (key: `rfs_products`).
3. Add to cart, checkout; orders are posted to Netlify Forms when hosted.

Deploy to Netlify
1. Create a new site on Netlify and connect to this repository (or drag & drop the folder in the Netlify UI).
2. Set the build/publish directory to the project root (this repo is a static site). `netlify.toml` is included.
3. Visit Site settings → Forms and confirm Netlify detected the `contact` and `orders` forms. Configure email notifications to `nghodekar863@gmail.com`.

Payment gateway (next step)
- This prototype captures orders and customer info. To accept payments, integrate a payment gateway (Stripe, Razorpay, PayPal). Recommended approach:
  1. Add a serverless function (Netlify Functions / AWS Lambda) to create payment intents securely.
  2. Use the gateway's client SDK on the checkout page to collect card details and confirm payments.
  3. On successful payment, submit the order to Netlify Forms (or persist to a database) with payment confirmation.

If you want, I can implement a Stripe/Razorpay integration as the next step — I will add serverless functions, secure keys handling, and client checkout UI.

Notes
- This project purposely uses localStorage for product data to keep it self-contained. For production, back the product catalog and orders with a real backend and a database.
# the-royal-furniture-store
