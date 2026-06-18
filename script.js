const STORAGE_KEY = 'rfs_products_v2';
const CART_KEY = 'rfs_cart_v2';

// Seed products if none exist
function seedProducts(){
  const existing = JSON.parse(localStorage.getItem(STORAGE_KEY)||'[]');
  if(existing.length) return;
  const samples = [
    {id:1,title:'Heritage Teak Console',price:49999,desc:'Hand-carved teak console table with brass inlay.',image:'https://images.pexels.com/photos/279746/pexels-photo-279746.jpeg?auto=compress&cs=tinysrgb&w=800'},
    {id:2,title:'Royal Carved Armchair',price:29999,desc:'Upholstered armchair with carved solid wood frame.',image:'https://images.pexels.com/photos/1034584/pexels-photo-1034584.jpeg?auto=compress&cs=tinysrgb&w=800'},
    {id:3,title:'Antique Dining Table',price:89999,desc:'Large dining table for 8, reclaimed wood.',image:'https://images.pexels.com/photos/2082087/pexels-photo-2082087.jpeg?auto=compress&cs=tinysrgb&w=800'},
    {id:4,title:'Temple Door Cabinet',price:75999,desc:'Intricately carved cabinet inspired by temple doors.',image:'https://images.pexels.com/photos/276583/pexels-photo-276583.jpeg?auto=compress&cs=tinysrgb&w=800'},
    {id:5,title:'Heritage Mirror Frame',price:15999,desc:'Gilded mirror with traditional motifs.',image:'https://images.pexels.com/photos/37347/office-sitting-room-executive-sitting.jpg?auto=compress&cs=tinysrgb&w=800'},
    {id:6,title:'Artisan Coffee Table',price:12999,desc:'Low-profile coffee table finished with natural oils.',image:'https://images.pexels.com/photos/1454806/pexels-photo-1454806.jpeg?auto=compress&cs=tinysrgb&w=800'}
  ];
  localStorage.setItem(STORAGE_KEY, JSON.stringify(samples));
}

seedProducts();

const $ = (sel, el=document)=> el.querySelector(sel);
const $$ = (sel, el=document)=> Array.from(el.querySelectorAll(sel));

function readProducts(){ return JSON.parse(localStorage.getItem(STORAGE_KEY)||'[]'); }
function readCart(){ return JSON.parse(localStorage.getItem(CART_KEY)||'[]'); }
function saveCart(cart){ localStorage.setItem(CART_KEY, JSON.stringify(cart)); renderCartCount(); renderCartItems(); }

// Render products
function renderProducts(filter=''){ 
  const container = $('#products'); 
  if(!container) return;
  container.innerHTML='';
  const products = readProducts();
  let list = products.slice();
  const q = filter.toLowerCase();
  if(q) list = list.filter(p=> (p.title+p.desc).toLowerCase().includes(q));
  
  list.forEach(p=>{
    const el = document.createElement('div'); 
    el.className='bg-white/5 border border-[#3E1911]/10 rounded overflow-hidden flex flex-col group shadow-lg';
    el.innerHTML = `
      <div class="relative overflow-hidden h-64">
          <img src="${p.image}" alt="${p.title}" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500">
      </div>
      <div class="p-6 flex flex-col flex-1 bg-white">
          <h4 class="font-serif text-2xl text-[#3E1911] mb-2" style="font-family: 'Cinzel', serif;">${p.title}</h4>
          <p class="text-[#3E1911]/70 mb-4 flex-1">${p.desc}</p>
          <div class="flex items-center justify-between mt-auto">
              <span class="text-xl font-bold text-[#3E1911]">₹${p.price.toLocaleString()}</span>
              <button class="add-to-cart px-4 py-2 bg-[#3E1911] text-[#C5A059] rounded hover:bg-[#2A110B] transition-colors" data-id="${p.id}">Add to Cart</button>
          </div>
      </div>`;
    container.appendChild(el);
  });
}

function addToCart(id, qty=1){ 
  const products = readProducts(); 
  const item = products.find(p=>p.id==id); 
  if(!item) return;
  const cart = readCart(); 
  const existing = cart.find(c=>c.id==id);
  if(existing) existing.qty += qty; 
  else cart.push({id:item.id,title:item.title,price:item.price,image:item.image,qty});
  saveCart(cart); 
  openCart();
}

function updateQty(id, delta){ 
  const cart = readCart(); 
  const it = cart.find(c=>c.id==id); 
  if(!it) return; 
  it.qty += delta; 
  if(it.qty<=0) {
      removeFromCart(id);
      return;
  }
  saveCart(cart); 
}

function removeFromCart(id){ 
  let cart = readCart(); 
  cart = cart.filter(c=>c.id!=id); 
  saveCart(cart); 
}

function renderCartItems(){ 
  const el = $('#cart-items'); 
  if(!el) return;
  const cart = readCart(); 
  el.innerHTML=''; 
  if(!cart.length){ 
    el.innerHTML='<div class="text-center mt-10 opacity-70">Your cart is empty.</div>'; 
    $('#cart-total').textContent = '₹0'; 
    return; 
  }
  
  let total=0; 
  cart.forEach(i=>{ 
    total += i.price * i.qty; 
    const node = document.createElement('div'); 
    node.className='flex gap-4 pb-4 border-b border-[#3E1911]/10'; 
    node.innerHTML = `
      <img src="${i.image}" class="w-20 h-20 object-cover rounded">
      <div class="flex-1 flex flex-col justify-between">
          <div>
            <div class="font-bold text-[#3E1911]">${i.title}</div>
            <div class="text-sm opacity-80">₹${i.price.toLocaleString()}</div>
          </div>
          <div class="flex items-center gap-3 mt-2">
              <div class="flex items-center border border-[#3E1911]/30 rounded">
                  <button type="button" class="px-3 py-1 hover:bg-[#3E1911]/10 qty-btn" data-id="${i.id}" data-delta="-1">-</button>
                  <span class="px-2 w-8 text-center">${i.qty}</span>
                  <button type="button" class="px-3 py-1 hover:bg-[#3E1911]/10 qty-btn" data-id="${i.id}" data-delta="1">+</button>
              </div>
              <button type="button" class="text-red-500 text-sm hover:underline remove-btn ml-auto" data-id="${i.id}">Remove</button>
          </div>
      </div>
    `; 
    el.appendChild(node); 
  });
  $('#cart-total').textContent = '₹' + total.toLocaleString();
}

function renderCartCount(){ 
  const cart = readCart(); 
  const count = cart.reduce((s,i)=>s+i.qty,0); 
  const badge = $('#cart-count');
  const cartBtn = $('#cart-btn');
  if(badge) badge.textContent = count; 
  if(cartBtn) {
      if(count > 0) cartBtn.style.display = '';
      else cartBtn.style.display = 'none';
  }
}

// UI Interactions
const cartDrawer = $('#cart-drawer');
const cartOverlay = $('#cart-overlay');
const modalContainer = $('#modal-container');
const modals = $$('#modal-container > div:not(#modal-backdrop)');

function openCart() {
    cartDrawer.classList.remove('translate-x-full');
    cartOverlay.classList.remove('hidden');
}

function closeCart() {
    cartDrawer.classList.add('translate-x-full');
    cartOverlay.classList.add('hidden');
}

function openModal(id) {
    closeCart(); // close cart if open
    modalContainer.classList.remove('hidden');
    modalContainer.classList.add('flex');
    modals.forEach(m => m.classList.add('hidden'));
    $(`#${id}`).classList.remove('hidden');
}

function closeModals() {
    modalContainer.classList.add('hidden');
    modalContainer.classList.remove('flex');
    modals.forEach(m => m.classList.add('hidden'));
}

// Event Listeners
document.addEventListener('click', e => {
    // Add to cart
    if(e.target.closest('.add-to-cart')) {
        addToCart(Number(e.target.closest('.add-to-cart').dataset.id));
    }
    // Qty change
    if(e.target.closest('.qty-btn')) {
        const btn = e.target.closest('.qty-btn');
        updateQty(Number(btn.dataset.id), Number(btn.dataset.delta));
    }
    // Remove from cart
    if(e.target.closest('.remove-btn')) {
        removeFromCart(Number(e.target.closest('.remove-btn').dataset.id));
    }
    
    // Cart open/close
    if(e.target.closest('#cart-btn')) openCart();
    if(e.target.closest('#close-cart') || e.target === cartOverlay) closeCart();
    
    // Modal open/close
    if(e.target.closest('.modal-close') || e.target === $('#modal-backdrop')) closeModals();
    if(e.target.closest('#auth-btn')) openModal('auth-modal');
    if(e.target.closest('#checkout-btn')) {
        if(readCart().length === 0) return alert('Your cart is empty');
        openModal('checkout-modal');
    }
});

// Admin Auth Logic
$('#auth-submit')?.addEventListener('click', () => {
    const email = $('#auth-email').value.trim();
    if(email === 'nghodekar863@gmail.com') {
        $('#admin-link').classList.remove('hidden');
        $('#auth-btn').classList.add('hidden'); // hide login
        closeModals();
        alert('Admin access granted.');
    } else {
        $('#auth-error').classList.remove('hidden');
    }
});

// Search & Sort
$('#search')?.addEventListener('input', e => renderProducts(e.target.value));
$('#sort')?.addEventListener('change', e => {
  const v = e.target.value; 
  let list = readProducts(); 
  if(v==='price-asc') list.sort((a,b)=>a.price-b.price); 
  if(v==='price-desc') list.sort((a,b)=>b.price-a.price); 
  localStorage.setItem(STORAGE_KEY, JSON.stringify(list)); 
  renderProducts($('#search').value);
});

// Checkout Flow
let currentOrder = null;
document.addEventListener('submit', (e) => {
    if(e.target.id !== 'checkout-form') return;
    e.preventDefault();
    const cart = readCart(); 
    if(!cart.length) return;
    
    currentOrder = {
        id: Date.now(),
        customer: {
            name: $('#cust-name').value,
            email: $('#cust-email').value,
            phone: $('#cust-phone').value,
            address: `${$('#addr1').value}, ${$('#city').value}, ${$('#state').value} ${$('#zip').value}`
        },
        items: cart,
        total: cart.reduce((s,i)=>s+i.price*i.qty,0)
    };
    
    openModal('mock-payment-modal');
});

// Payment Simulation
$('#pay-success')?.addEventListener('click', async () => {
    const btn = $('#pay-success');
    const originalText = btn.textContent;
    btn.textContent = 'Processing...';
    btn.disabled = true;
    
    await new Promise(r => setTimeout(r, 1500)); // simulate network
    
    // Process form submission to netlify invisibly
    const fd = new FormData();
    fd.append('form-name', 'orders');
    fd.append('name', currentOrder.customer.name);
    fd.append('email', currentOrder.customer.email);
    fd.append('order-data', JSON.stringify(currentOrder, null, 2));
    
    try {
        await fetch('/', { method: 'POST', body: fd });
    } catch(e) {
        console.warn('Offline mock submit');
    }
    
    saveCart([]); // clear cart
    btn.textContent = originalText;
    btn.disabled = false;
    closeModals();
    alert(`Payment successful! Order #${currentOrder.id} confirmed.`);
    currentOrder = null;
    
    // Reset checkout form
    $('#checkout-form').reset();
});

$('#pay-fail')?.addEventListener('click', async () => {
    const btn = $('#pay-fail');
    btn.textContent = 'Declined...';
    await new Promise(r => setTimeout(r, 1000));
    btn.textContent = 'Simulate Failure';
    alert('Payment declined. Please try again.');
});

// Audio Logic
const bgAudio = $('#bg-audio');
const muteBtn = $('#mute-btn');
const muteIcon = $('#mute-icon');
const unmuteIcon = $('#unmute-icon');

function updateAudioIcon(isMuted) {
    if(!muteIcon || !unmuteIcon) return;
    if(isMuted) {
        muteIcon.classList.remove('hidden');
        muteIcon.classList.add('block');
        unmuteIcon.classList.remove('block');
        unmuteIcon.classList.add('hidden');
    } else {
        muteIcon.classList.remove('block');
        muteIcon.classList.add('hidden');
        unmuteIcon.classList.remove('hidden');
        unmuteIcon.classList.add('block');
    }
}

if(bgAudio && muteBtn) {
    bgAudio.volume = 0.3;
    let isMuted = false;
    bgAudio.muted = false;
    
    // Attempt autoplay
    bgAudio.play().then(() => {
        updateAudioIcon(false);
    }).catch(e => {
        console.log('Autoplay blocked. User interaction needed.', e);
        isMuted = true;
        bgAudio.muted = true;
        updateAudioIcon(true);
    });

    muteBtn.addEventListener('click', () => {
        isMuted = !isMuted;
        bgAudio.muted = isMuted;
        if(!isMuted) {
            bgAudio.play().catch(e => console.log('Play blocked', e));
            updateAudioIcon(false);
        } else {
            bgAudio.pause();
            updateAudioIcon(true);
        }
    });
}



// Init
renderProducts();
renderCartCount();
renderCartItems();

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
