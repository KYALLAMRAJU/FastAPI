# How audio.js and audio.html are Connected

## ⚠️ Key Fact: `audio.js` is NOT used!

The `static/js/audio.js` file existed but was **deleted** — it was a duplicate.
All the JavaScript lives **inline** inside `audio.html` itself, wrapped in a `<script>` tag at the bottom of the file (around lines 808–1249).

```
audio.html  (lines 808–1249)
  └── <script>(function(){ ... AUDIO_DATA ... player logic ... })();</script>
```

---

## How the HTML ↔ JS Connection Works (inside audio.html)

The HTML and JS are connected through **HTML `id` and `data-*` attributes**.

### 1. Collection Cards → JS via `data-category`
```html
<!-- HTML (audio.html ~line 618) -->
<div class="audio-collection-card" data-category="upanisad" ...>

<!-- JS reads this to know which category to open -->
document.querySelectorAll('.audio-collection-card').forEach(card => {
    card.addEventListener('click', () => openPanel(card.dataset.category));
});
```

### 2. Player Controls → JS via `id`
```html
<!-- HTML elements -->
<button id="playPauseBtn">
<div id="progressBar">
<input id="volumeSlider">
<audio id="mainAudioPlayer">

<!-- JS connects to them -->
const mainAudio = document.getElementById('mainAudioPlayer');
const playPauseBtn = document.getElementById('playPauseBtn');
```

---

## How to Add a New Section (e.g., "Yoga Sutras")

You need to make changes in **2 places, both inside `audio.html`**:

### Step 1 — Add tracks to `AUDIO_DATA` (JS, ~line 812)
```javascript
// Inside the AUDIO_DATA object, add a new key:
yogasutra: {
    label: 'Yoga Sutra Pravachanam',
    icon: 'fa-lotus',   // Font Awesome icon class
    tracks: [
        { title: 'Pada 1 – Samadhi Pada',  file: '/static/audio/yogasutra/pada1.mp3', duration: '60:00' },
        { title: 'Pada 2 – Sadhana Pada',  file: '/static/audio/yogasutra/pada2.mp3', duration: '55:00' },
    ]
},
```

### Step 2 — Add a card in the HTML grid (~line 700)
```html
<div class="audio-collection-card" data-category="yogasutra" tabindex="0" role="button" aria-label="Open Yoga Sutra Pravachanam">
    <div class="collection-glow glow-teal"></div>
    <div class="collection-icon-wrap">
        <i class="fas fa-lotus"></i>
    </div>
    <div class="collection-info">
        <h3>Yoga Sutra Pravachanam</h3>
        <p>Patanjali's Yoga Sutras — the science of mind mastery</p>
        <div class="collection-meta">
            <span><i class="fas fa-play-circle"></i> 4 Padas</span>
        </div>
    </div>
    <div class="collection-arrow"><i class="fas fa-chevron-right"></i></div>
    <div class="card-ripple"></div>
</div>
```

> **That's it!** The stats (total tracks, total hours) update **automatically** because `computeStats()` reads from `AUDIO_DATA` at runtime — no manual number editing needed.

---

## File Summary

| File | Role | Edit needed? |
|------|------|-------------|
| `templates/htmlfiles/audio.html` | **Everything** — HTML structure, CSS styles, AND all JS logic | ✅ Yes |
| `static/css/home.css` | Global site CSS (may affect audio page slightly) | Only if fixing styles |

---

## Where Things Live in audio.html

| Lines | What's there |
|-------|-------------|
| 1–589 | CSS `<style>` block |
| 590–807 | HTML structure (hero, cards grid, track panel, player) |
| 808–1249 | `<script>` block (AUDIO_DATA + all JS logic) |

