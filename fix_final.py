import re

with open("index.html", "r") as f:
    html = f.read()

# 1. Fix Chapter 1 Image to images/lord.jpg
html = re.sub(
    r'<img src="https://images.unsplash.com/photo-1605406575497-[^"]*" alt="Hindu Man"',
    r'<img src="images/lord.jpg" alt="Lord"',
    html
)

# 2. Fix Audio Source and Mute Button icon/size
# Better soothing audio, e.g. a soft ambient pad
new_audio_src = "https://cdn.pixabay.com/download/audio/2022/05/27/audio_1808fbf07a.mp3?filename=ambient-piano-amp-strings-10711.mp3"
html = re.sub(
    r'<source src="[^"]*indian-flute[^"]*" type="audio/mpeg">',
    f'<source src="{new_audio_src}" type="audio/mpeg">',
    html
)

# Replace the giant mute button with a small SVG
mute_svg = '''
<button id="mute-btn" class="absolute top-24 right-6 z-[60] text-[#E8DCC4] hover:text-[#C5A059] transition-colors bg-[#3E1911]/50 p-2 rounded-full backdrop-blur-sm border border-[#C5A059]/20 flex items-center justify-center w-10 h-10 group" title="Toggle Sound">
    <svg id="mute-icon" class="w-5 h-5 hidden" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z" clip-rule="evenodd" /><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 14l2-2m0 0l2-2m-2 2l-2-2m2 2l2 2" /></svg>
    <svg id="unmute-icon" class="w-5 h-5 block" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.536 8.464a5 5 0 010 7.072m2.828-9.9a9 9 0 010 12.728M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z" /></svg>
</button>
'''
html = re.sub(
    r'<button id="mute-btn"[^>]*>🔇</button>',
    mute_svg,
    html
)

# 3. Move Contact Us just above Footer
# Contact us is <section id="contact"> ... </section>
contact_match = re.search(r'<section id="contact".*?</section>', html, flags=re.DOTALL)
if contact_match:
    contact_str = contact_match.group(0)
    html = html.replace(contact_str, "")
    # Find footer
    html = html.replace('<footer class="bg-[#3E1911]', contact_str + '\n<footer class="bg-[#3E1911]')


# Write out the HTML
with open("index.html", "w") as f:
    f.write(html)
