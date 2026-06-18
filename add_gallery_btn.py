import re

with open('script.js', 'r') as f:
    js = f.read()

gallery_js = """
// Add 'Add to Cart' to gallery masonry items
document.querySelectorAll('.masonry-item').forEach((item, index) => {
    if(item.querySelector('img')) {
        item.classList.add('relative', 'group', 'cursor-pointer');
        
        // Remove existing btnOverlay if any to avoid duplicates
        const existing = item.querySelector('.btn-overlay-cart');
        if(existing) existing.remove();
        
        const btnOverlay = document.createElement('div');
        btnOverlay.className = 'btn-overlay-cart absolute inset-0 bg-black/50 opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex items-center justify-center z-[100] pointer-events-none';
        
        // Button must have pointer-events-auto to be clickable inside pointer-events-none overlay
        btnOverlay.innerHTML = `<button type="button" class="add-to-cart px-6 py-3 bg-[#C5A059] text-[#3E1911] font-bold tracking-widest uppercase rounded shadow-2xl transform translate-y-4 group-hover:translate-y-0 transition-all duration-300 pointer-events-auto" data-id="${(index % 6) + 1}">Add to Cart</button>`;
        
        item.appendChild(btnOverlay);
    }
});
"""

if "btn-overlay-cart" not in js:
    js += "\n" + gallery_js

with open('script.js', 'w') as f:
    f.write(js)
