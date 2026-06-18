import re

with open('index.html', 'r') as f:
    html = f.read()

# Update Audio Source
html = re.sub(
    r'<source src="[^"]*" type="audio/mpeg">',
    r'<source src="music/flute.mp3" type="audio/mpeg">',
    html
)

with open('index.html', 'w') as f:
    f.write(html)

with open('script.js', 'r') as f:
    js = f.read()

js = re.sub(r'// Add \'Add to Cart\' to gallery masonry items[\s\S]*?}, 500\);', '', js)

# We want to replace $('#checkout-form')?.addEventListener('submit', (e) => {
js = js.replace(
    "$('#checkout-form')?.addEventListener('submit', (e) => {",
    "document.addEventListener('submit', (e) => {\n    if(e.target.id !== 'checkout-form') return;"
)

with open('script.js', 'w') as f:
    f.write(js)
