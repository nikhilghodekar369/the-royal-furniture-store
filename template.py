import re

with open("raw_canvas.html", "r") as f:
    canvas_html = f.read()

# Replace the artist image in chapter 1
canvas_html = re.sub(
    r'<img src="https://images.pexels.com/photos/37011185[^"]*" alt="Master Craftsman"',
    r'<img src="https://images.unsplash.com/photo-1605406575497-015ab0d21b9b?auto=format&fit=crop&w=1200&q=80" alt="Hindu Man"',
    canvas_html
)

# We need to insert a nav bar at the top of the canvas_html.
# The canvas_html starts with <style>, <link>, and <body ...>
# We will split at <body ...>
body_match = re.search(r'<body[^>]*>', canvas_html)
if body_match:
    pre_body = canvas_html[:body_match.end()]
    post_body = canvas_html[body_match.end():]
else:
    pre_body = "<body>"
    post_body = canvas_html

nav_html = """
    <!-- Custom Header for App -->
    <header class="fixed top-0 w-full bg-[#3E1911]/90 backdrop-blur-sm z-50 border-b border-[#C5A059]/20 transition-all">
        <div class="max-w-7xl mx-auto px-6 h-20 flex items-center justify-between">
            <div class="font-serif text-[#C5A059] text-xl" style="font-family: 'Cinzel', serif;">The Royal Furniture Store</div>
            <nav class="flex items-center gap-6 text-[#E8DCC4] font-sans text-sm tracking-wider">
                <a href="#hero" class="hover:text-[#C5A059] transition-colors">HOME</a>
                <a href="#story" class="hover:text-[#C5A059] transition-colors">HERITAGE</a>
                <a href="#shop" class="hover:text-[#C5A059] transition-colors">SHOP</a>
                <button id="auth-btn" class="hover:text-[#C5A059] transition-colors uppercase">Login</button>
                <a href="admin.html" id="admin-link" class="hidden hover:text-[#C5A059] transition-colors text-red-400">ADMIN</a>
                <button id="cart-btn" class="flex items-center gap-2 border border-[#C5A059]/50 px-4 py-2 rounded-full hover:bg-[#C5A059] hover:text-[#3E1911] transition-all">
                    CART (<span id="cart-count">0</span>)
                </button>
            </nav>
        </div>
    </header>
"""

# Now we need to append the Shop section and modals at the end before </body>
shop_html = """
    <!-- Shop Section -->
    <section id="shop" class="bg-[#E8DCC4] py-32 px-6 md:px-20 relative">
        <div class="max-w-7xl mx-auto relative z-10">
            <div class="mb-16 text-center">
                <h2 class="text-4xl md:text-6xl font-serif text-[#3E1911] mb-6" style="font-family: 'Cinzel', serif;">The Collection</h2>
                <p class="text-[#3E1911]/80 max-w-2xl mx-auto text-lg">Bring home the legacy of royal craftsmanship. Browse our exquisite selection of fine furniture.</p>
            </div>
            
            <div class="flex justify-between items-center mb-8">
                <input id="search" type="text" placeholder="Search heritage pieces..." class="bg-transparent border-b border-[#3E1911]/30 pb-2 text-[#3E1911] placeholder:text-[#3E1911]/50 focus:outline-none focus:border-[#C5A059] w-64">
                <select id="sort" class="bg-transparent border-b border-[#3E1911]/30 pb-2 text-[#3E1911] focus:outline-none focus:border-[#C5A059]">
                    <option value="default">Sort by</option>
                    <option value="price-asc">Price: Low to High</option>
                    <option value="price-desc">Price: High to Low</option>
                </select>
            </div>

            <div id="products" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-12">
                <!-- Products injected by JS -->
            </div>
        </div>
    </section>

    <!-- Cart Drawer -->
    <div id="cart-drawer" class="fixed top-0 right-0 h-full w-full max-w-md bg-[#E8DCC4] shadow-2xl z-[100] transform translate-x-full transition-transform duration-300 flex flex-col text-[#3E1911]">
        <div class="p-6 border-b border-[#3E1911]/10 flex justify-between items-center bg-[#E8DCC4]">
            <h3 class="text-2xl font-serif" style="font-family: 'Cinzel', serif;">Your Cart</h3>
            <button id="close-cart" class="text-3xl hover:text-[#C5A059]">&times;</button>
        </div>
        <div id="cart-items" class="flex-1 overflow-y-auto p-6 flex flex-col gap-6">
            <!-- Cart items here -->
        </div>
        <div class="p-6 border-t border-[#3E1911]/10 bg-[#E8DCC4]">
            <div class="flex justify-between mb-6 text-xl font-bold">
                <span>Total:</span>
                <span id="cart-total">₹0</span>
            </div>
            <button id="checkout-btn" class="w-full bg-[#3E1911] text-[#C5A059] py-4 rounded hover:bg-[#2A110B] transition-colors font-bold tracking-widest uppercase">Proceed to Checkout</button>
        </div>
    </div>
    
    <!-- Cart Overlay -->
    <div id="cart-overlay" class="fixed inset-0 bg-black/50 z-[90] hidden backdrop-blur-sm transition-opacity"></div>

    <!-- Modals Overlay Container -->
    <div id="modal-container" class="fixed inset-0 z-[200] hidden items-center justify-center p-4">
        <div id="modal-backdrop" class="absolute inset-0 bg-black/80 backdrop-blur-md"></div>
        
        <!-- Auth Modal -->
        <div id="auth-modal" class="relative bg-[#E8DCC4] p-8 rounded shadow-2xl max-w-sm w-full hidden text-[#3E1911]">
            <button class="modal-close absolute top-4 right-4 text-2xl">&times;</button>
            <h3 class="text-2xl font-serif mb-4" style="font-family: 'Cinzel', serif;">Admin Access</h3>
            <p class="mb-4 text-sm opacity-80">Enter your email to verify permissions.</p>
            <input type="email" id="auth-email" placeholder="Email Address" class="w-full p-3 mb-4 bg-transparent border border-[#3E1911]/30 rounded focus:border-[#C5A059] focus:outline-none">
            <button id="auth-submit" class="w-full bg-[#3E1911] text-[#C5A059] py-3 rounded uppercase font-bold tracking-wider">Verify</button>
            <p id="auth-error" class="text-red-600 text-sm mt-2 hidden">Access denied.</p>
        </div>

        <!-- Checkout Modal -->
        <div id="checkout-modal" class="relative bg-[#E8DCC4] p-8 rounded shadow-2xl max-w-2xl w-full hidden text-[#3E1911] max-h-[90vh] overflow-y-auto">
            <button class="modal-close absolute top-4 right-4 text-2xl hover:text-[#C5A059]">&times;</button>
            <h3 class="text-3xl font-serif mb-6" style="font-family: 'Cinzel', serif;">Secure Checkout</h3>
            
            <form id="checkout-form" class="flex flex-col gap-4">
                <div class="grid grid-cols-2 gap-4">
                    <div><label class="block text-sm mb-1">Full Name</label><input required id="cust-name" class="w-full p-2 border border-[#3E1911]/30 rounded bg-transparent"></div>
                    <div><label class="block text-sm mb-1">Email</label><input required type="email" id="cust-email" class="w-full p-2 border border-[#3E1911]/30 rounded bg-transparent"></div>
                </div>
                <div><label class="block text-sm mb-1">Phone</label><input required type="tel" id="cust-phone" class="w-full p-2 border border-[#3E1911]/30 rounded bg-transparent"></div>
                <div><label class="block text-sm mb-1">Address</label><input required id="addr1" class="w-full p-2 border border-[#3E1911]/30 rounded bg-transparent"></div>
                <div class="grid grid-cols-3 gap-4">
                    <div><label class="block text-sm mb-1">City</label><input required id="city" class="w-full p-2 border border-[#3E1911]/30 rounded bg-transparent"></div>
                    <div><label class="block text-sm mb-1">State</label><input required id="state" class="w-full p-2 border border-[#3E1911]/30 rounded bg-transparent"></div>
                    <div><label class="block text-sm mb-1">ZIP</label><input required id="zip" class="w-full p-2 border border-[#3E1911]/30 rounded bg-transparent"></div>
                </div>
                
                <div class="mt-6 flex justify-end gap-4 border-t border-[#3E1911]/20 pt-6">
                    <button type="button" class="modal-close px-6 py-2 border border-[#3E1911] rounded hover:bg-[#3E1911] hover:text-[#E8DCC4] transition-colors">Cancel</button>
                    <button type="submit" class="px-8 py-2 bg-[#3E1911] text-[#C5A059] rounded hover:bg-[#2A110B] transition-colors font-bold uppercase tracking-wider">Place Order</button>
                </div>
            </form>
        </div>
        
        <!-- Mock Payment Modal -->
        <div id="mock-payment-modal" class="relative bg-[#3E1911] text-[#E8DCC4] p-8 rounded shadow-2xl max-w-sm w-full hidden">
            <h3 class="text-2xl font-serif mb-2 text-[#C5A059]" style="font-family: 'Cinzel', serif;">Processing Payment</h3>
            <p class="text-sm opacity-80 mb-6">Demo mode. Choose a simulation option.</p>
            
            <div class="flex flex-col gap-4">
                <button id="pay-success" class="w-full py-3 bg-[#C5A059] text-[#3E1911] font-bold rounded">Simulate Success</button>
                <button id="pay-fail" class="w-full py-3 border border-[#E8DCC4]/30 rounded hover:bg-[#E8DCC4]/10">Simulate Failure</button>
            </div>
        </div>
    </div>
"""

full_html = f"""<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width,initial-scale=1" />
    <title>The Royal Furniture Store</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
      tailwind.config = {{
        theme: {{
          extend: {{
            colors: {{
              brand: '#3E1911',
              gold: '#C5A059',
              cream: '#E8DCC4'
            }}
          }}
        }}
      }}
    </script>
{pre_body}
{nav_html}
{post_body}
{shop_html}
    <script src="script.js"></script>
</body>
</html>"""

# Fix missing closing tags if necessary, but string concat should be fine.
# Note: we replaced the closing </body> inside post_body with our shop_html and script, 
# wait, post_body HAS the closing </body>. 
# Let's cleanly inject BEFORE </body>
full_html = full_html.replace('</body>', '')

with open("index.html", "w") as out:
    out.write(full_html)

