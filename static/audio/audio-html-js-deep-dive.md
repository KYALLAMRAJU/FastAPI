# Complete HTML ↔ JavaScript Linkage — `audio.html`

Everything lives in **one single file**: `templates/htmlfiles/audio.html`

```
Lines   1 –   7   → Django template tags (extends base, load static)
Lines   8 – 589   → <style> block  (all CSS)
Lines 590 – 807   → HTML structure (hero, cards, panel, player)
Lines 808 – 1249  → <script> block (all JavaScript)
```

---

## BRIDGE 1 — Stats Counter: JS writes into HTML elements by `id`

### HTML side (lines ~575–593)
```html
<span class="stat-number" id="statCollections">–</span>
<span class="stat-number" id="statTracks">–</span>
<span class="stat-number" id="statHours">–</span>
<span class="stat-number" id="statLanguages">–</span>
```
The page initially shows `–` dashes.

### JS side (lines ~900–920)
```js
// 1. Count everything from AUDIO_DATA automatically
function computeStats() {
    const collections = Object.keys(AUDIO_DATA).length;   // → 5
    let totalTracks = 0;
    let totalMinutes = 0;
    Object.values(AUDIO_DATA).forEach(cat => {
        totalTracks += cat.tracks.length;
        cat.tracks.forEach(t => {
            const parts = t.duration.split(':');
            totalMinutes += parseInt(parts[0]) + parseInt(parts[1]) / 60;
        });
    });
    return { collections, tracks: totalTracks, hours: Math.floor(totalMinutes/60), languages: LANGUAGES.length };
}

// 2. Animate numbers counting up from 0 → target
function animateCounter(el, target, suffix, duration) { ... }

// 3. On page load, grab the HTML elements by id and fill them
(function renderStats() {
    const s = computeStats();
    animateCounter(document.getElementById('statCollections'), s.collections, '',  900);
    //              ↑ grabs <span id="statCollections"> from HTML above
    animateCounter(document.getElementById('statTracks'),      s.tracks,      '+', 900);
    animateCounter(document.getElementById('statHours'),       s.hours,       '+', 900);
    animateCounter(document.getElementById('statLanguages'),   s.languages,   '',  900);
})();
```
> **Key:** `document.getElementById('statCollections')` finds the exact `<span>` with that `id` in the HTML. JS then types numbers into it.

---

## BRIDGE 2 — Collection Cards: `data-category` links card → panel

### HTML side (lines ~618–716)
```html
<div class="audio-collection-card"  data-category="upanisad"     ...>
<div class="audio-collection-card"  data-category="bhagavadgita" ...>
<div class="audio-collection-card"  data-category="grantha"      ...>
<div class="audio-collection-card"  data-category="vidyaranya"   ...>
<div class="audio-collection-card"  data-category="sutra"        ...>
```
The **`data-category` value must exactly match a key in `AUDIO_DATA`**.

### JS side (lines ~1140–1155)
```js
document.querySelectorAll('.audio-collection-card').forEach(function(card) {
    function go() {
        card.classList.add('rippling');               // ← visual ripple on the card
        setTimeout(() => card.classList.remove('rippling'), 600);
        openPanel(card.dataset.category);             // ← reads data-category="upanisad" etc.
    }
    card.addEventListener('click', go);
    card.addEventListener('keydown', function(e) {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); }
    });
});
```
`card.dataset.category` reads the `data-category="upanisad"` attribute directly from the DOM element.

### JS: `openPanel()` function (lines ~1010–1030)
```js
function openPanel(category) {           // category = "upanisad"
    const data = AUDIO_DATA[category];   // ← looks up "upanisad" key in AUDIO_DATA object
    currentCategory = category;
    currentTracks   = data.tracks;       // ← gets the 7 tracks for Upanishad

    panelTitle.textContent    = data.label;  // → writes "Upanishad Pravachanam" into:
    //  ↑ document.getElementById('panelTitle') — panel header in HTML (line ~726)

    panelCategory.textContent = category.toUpperCase(); // → "UPANISAD"
    panelIcon.className       = 'fas ' + data.icon + ' track-panel-icon'; // → fa-scroll icon

    renderTracks(data.tracks);           // ← dynamically builds the <li> list

    trackPanel.classList.add('open');    // ← slides the panel in (CSS transition)
    trackPanelBackdrop.classList.add('active');
}
```

---

## BRIDGE 3 — Slide Panel: JS creates `<li>` rows dynamically

### HTML side (lines ~726–730) — starts empty
```html
<ul class="track-list" id="trackList" role="list"></ul>
<!-- This is EMPTY in the HTML. JS fills it at runtime. -->
```

### JS: `renderTracks()` (lines ~1055–1090)
```js
function renderTracks(tracks) {
    trackListEl.innerHTML = '';          // clears old list
    tracks.forEach(function(track) {
        const li = document.createElement('li');
        li.className = 'track-item';
        li.dataset.idx = origIdx;        // ← data-idx used to know which track to play
        li.innerHTML =
            '<span class="track-num">' + (origIdx + 1) + '</span>' +
            '<span class="track-name">' + track.title + '</span>' +
            '<span class="track-duration">' + track.duration + '</span>' +
            '<button class="track-play-btn">▶</button>';

        li.addEventListener('click', function() { playAt(origIdx); }); // ← click → playAt()
        trackListEl.appendChild(li);     // ← inserts <li> into <ul id="trackList">
    });
}
```

---

## BRIDGE 4 — Music Player: `id` attributes on every control element

### HTML side (lines ~763–805) — the sticky player bar
```html
<audio id="mainAudioPlayer"></audio>           ← the actual HTML5 audio engine
<button id="playPauseBtn">                     ← play/pause button
<i id="playPauseIcon">                         ← icon inside that button (fa-play ↔ fa-pause)
<button id="prevBtn">                          ← previous track
<button id="nextBtn">                          ← next track
<div id="progressBar">                         ← the clickable seek bar container
<div id="progressFill">                        ← the filled portion (width changes as audio plays)
<div id="progressThumb">                       ← the draggable circle on the bar
<span id="currentTime">0:00</span>             ← elapsed time display
<span id="totalTime">0:00</span>               ← total duration display
<input id="volumeSlider">                      ← volume range input
<i id="volIcon">                               ← volume icon
<div id="playerArtWave">                       ← waveform animation in player art area
<div id="playerTrackName">Select a track</div> ← track title shown in player
<div id="playerCategory">–</div>              ← category label shown in player
```

### JS side (lines ~930–960) — ALL grabbed at script startup
```js
const mainAudio       = document.getElementById('mainAudioPlayer');
const playPauseBtn    = document.getElementById('playPauseBtn');
const playPauseIcon   = document.getElementById('playPauseIcon');
const prevBtn         = document.getElementById('prevBtn');
const nextBtn         = document.getElementById('nextBtn');
const progressBar     = document.getElementById('progressBar');
const progressFill    = document.getElementById('progressFill');
const progressThumb   = document.getElementById('progressThumb');
const currentTimeEl   = document.getElementById('currentTime');
const totalTimeEl     = document.getElementById('totalTime');
const volumeSlider    = document.getElementById('volumeSlider');
const volIcon         = document.getElementById('volIcon');
const playerArtWave   = document.getElementById('playerArtWave');
const playerTrackName = document.getElementById('playerTrackName');
const playerCategoryEl= document.getElementById('playerCategory');
const stickyPlayer    = document.getElementById('stickyPlayer');
```

---

## BRIDGE 5 — Playback: `playAt(idx)` — the core function

### Called when user clicks a track row (lines ~1104–1130)
```js
function playAt(idx) {
    currentIndex = idx;
    const track = currentTracks[idx];   // ← get track object { title, file, duration }

    mainAudio.src = track.file;         // → sets the <audio> src to e.g. /static/audio/bhagavadgita/ch01.mp3
    mainAudio.volume = parseFloat(volumeSlider.value);
    mainAudio.play();                   // → browser starts streaming the audio

    playerTrackName.textContent = track.title;   // → updates <div id="playerTrackName">
    playerCategoryEl.textContent = data.label;   // → updates <div id="playerCategory">

    setIcon(true);                      // → changes <i id="playPauseIcon"> to fa-pause
    stickyPlayer.classList.remove('hidden'); // → shows the bottom player bar (CSS class)
    playerArtWave.classList.add('active');  // → starts the waveform animation
}
```

---

## BRIDGE 6 — Progress bar: Live sync every frame

### HTML: just two `div`s inside `progressBar` (line ~787–793)
```html
<div class="player-progress-bar" id="progressBar">
    <div class="player-progress-fill" id="progressFill"></div>
    <div class="player-progress-thumb" id="progressThumb"></div>
</div>
```

### JS: `timeupdate` fires ~4× per second while audio plays (lines ~1175–1183)
```js
mainAudio.addEventListener('timeupdate', function() {
    const p = (mainAudio.currentTime / mainAudio.duration) * 100;  // → e.g. 34.5%
    progressFill.style.width = p + '%';   // → stretches the fill div visually
    progressThumb.style.left = p + '%';   // → moves the circle dot
    currentTimeEl.textContent = fmt(mainAudio.currentTime); // → "16:42"
});
```

---

## BRIDGE 7 — Search box filters the rendered list

### HTML (line ~735)
```html
<input type="text" id="trackSearch" placeholder="Search tracks…">
```

### JS (lines ~1095–1102)
```js
trackSearch.addEventListener('input', function() {
    const q = trackSearch.value.trim().toLowerCase();  // what user typed
    renderTracks(
        q ? currentTracks.filter(t => t.title.toLowerCase().includes(q))
          : currentTracks     // if empty → show all tracks
    );
    // renderTracks() rebuilds the entire <ul> with matching results
});
```

---

## Complete Flow: User Clicks "Bhagavad Gita" Card

```
1. User clicks <div data-category="bhagavadgita">
         ↓
2. JS event listener fires → go() → openPanel("bhagavadgita")
         ↓
3. openPanel() looks up AUDIO_DATA["bhagavadgita"] → gets label + 18 tracks
         ↓
4. Writes label into <div id="panelTitle">
   Adds class "open" to <div id="trackPanel"> → CSS slides it in from right
         ↓
5. renderTracks() builds 18 <li> rows and inserts them into <ul id="trackList">
         ↓
6. User clicks Chapter 3 row → playAt(2)
         ↓
7. mainAudio.src = "/static/audio/bhagavadgita/ch03.mp3"
   mainAudio.play() → audio starts
   stickyPlayer.classList.remove('hidden') → bottom bar appears
         ↓
8. Every ~250ms: timeupdate → progressFill width + currentTime text update live
```

---

## Where to Make Changes

| What you want to do | Where in audio.html |
|---|---|
| Add/edit track titles or files | `AUDIO_DATA` object (~lines 812–878) |
| Add a new collection category | `AUDIO_DATA` object + new `<div data-category="...">` card in HTML grid (~line 615) |
| Change what stats show | `computeStats()` function + `<span id="stat...">` in HTML |
| Change player appearance | CSS classes in `<style>` block (lines 1–589) |
| Change player behaviour | `playAt()`, `openPanel()`, event listeners in `<script>` |
| Add a new language | `LANGUAGES` array (~line 881) |

