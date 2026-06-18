import re

with open('script.js', 'r') as f:
    js = f.read()

# Add a safety fallback
fallback = """
// Safety fallback for checkout
setTimeout(() => {
    const cf = document.getElementById('checkout-form');
    if(cf) {
        cf.onsubmit = function(e) {
            e.preventDefault();
            const cart = readCart(); 
            if(!cart.length) return;
            currentOrder = {
                id: Date.now(),
                customer: {
                    name: document.getElementById('cust-name').value,
                    email: document.getElementById('cust-email').value,
                    phone: document.getElementById('cust-phone').value,
                    address: document.getElementById('addr1').value + ', ' + document.getElementById('city').value
                },
                items: cart,
                total: cart.reduce((s,i)=>s+i.price*i.qty,0)
            };
            openModal('mock-payment-modal');
        };
    }
}, 1000);
"""

if "// Safety fallback for checkout" not in js:
    js += "\n" + fallback

with open('script.js', 'w') as f:
    f.write(js)
