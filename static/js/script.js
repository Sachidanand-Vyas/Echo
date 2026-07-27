// ---------------- Helper ----------------

function buildDashboardURL(metric, timeRange, length, createPlaylist = false) {

    let url = `/dashboard?metric=${metric}`;

    if (
        metric === "artists" ||
        metric === "tracks" ||
        metric === "stats"
    ) {
        url += `&time_range=${timeRange}`;
        url += `&length=${length}`;
    }

    else if (metric === "recents") {
        url += `&length=${length}`;
    }

    if (createPlaylist) {
        url += "&create=playlist";
    }

    return url;

}


// ---------------- Time Period ----------------

document.querySelectorAll('input[name="time_range"]').forEach(radio => {

    radio.addEventListener("change", function () {

        const metric = document.getElementById("ticket-type").value;

        const length =
            document.querySelector('input[name="length"]:checked')?.value || 10;

        window.location.href = buildDashboardURL(
            metric,
            this.value,
            length
        );

    });

});


// ---------------- Length ----------------

document.querySelectorAll('input[name="length"]').forEach(radio => {

    radio.addEventListener("change", function () {

        const metric = document.getElementById("ticket-type").value;

        const timeRange =
            document.querySelector('input[name="time_range"]:checked')?.value
            || "short_term";

        window.location.href = buildDashboardURL(
            metric,
            timeRange,
            this.value
        );

    });

});


// ---------------- Ticket Type ----------------

const ticketType = document.getElementById("ticket-type");

if (ticketType) {

    ticketType.addEventListener("change", function () {

        const metric = this.value;

        const timeRange =
            document.querySelector('input[name="time_range"]:checked')?.value
            || "short_term";

        const length =
            document.querySelector('input[name="length"]:checked')?.value
            || 10;

        if (metric === "album") {

            window.location.href = "/dashboard?metric=album";
            return;

        }

        if (metric === "custom") {

            window.location.href = "/dashboard?metric=custom";
            return;

        }

        window.location.href = buildDashboardURL(
            metric,
            timeRange,
            length
        );

    });

}

// ---------------- Playlist ----------------


// ---------------- Album Search ----------------

const albumSearch = document.getElementById("album-search");
const albumResults = document.getElementById("album-results");

if (albumSearch && albumResults) {

    let debounce;

    albumSearch.addEventListener("input", function () {

        clearTimeout(debounce);

        const query = this.value.trim();

        if (query.length < 2) {

            albumResults.innerHTML = "";
            return;

        }

        debounce = setTimeout(async () => {

            const response = await fetch(
                `/search_album?q=${encodeURIComponent(query)}`
            );

            const data = await response.json();

            albumResults.innerHTML = "";

            data.albums.forEach(album => {

                const item = document.createElement("div");

                item.className = "album-result";

                item.innerHTML = `
                    <img src="${album.image}" class="album-thumb">

                    <div class="album-details">

                        <strong>${album.name}</strong><br>

                        <small>
                            ${album.artists}
                            •
                            ${album.release_year}
                        </small>

                    </div>
                `;

                item.addEventListener("click", () => {

                    window.location.href =
                        `/dashboard?metric=album&album_id=${album.id}`;

                });

                albumResults.appendChild(item);

            });

        }, 300);

    });

}

// =====================================================
// CUSTOM TICKET
// =====================================================

const ticketTitleInput = document.getElementById("ticket-title");
const ticketSubtitleInput = document.getElementById("ticket-subtitle");
const issuedToInput = document.getElementById("issued-to");
const venueInput = document.getElementById("venue");
const zoneInput = document.getElementById("zone");

if (ticketTitleInput) {

    ticketTitleInput.addEventListener("input", function () {

        const title = document.querySelector(".ticket-title");

        if (title) {

            title.textContent =
                this.value || "YOUR TITLE";

        }

    });

}

if (ticketSubtitleInput) {

    ticketSubtitleInput.addEventListener("input", function () {

        const subtitle =
            document.querySelector(".ticket-subtitle");

        if (subtitle) {

            subtitle.textContent =
                this.value || "YOUR SUBTITLE";

        }

    });

}

if (issuedToInput) {

    issuedToInput.addEventListener("input", function () {

        const issued =
            document.querySelector(".issued-name");

        if (issued) {

            issued.textContent =
                this.value || "Guest";

        }

    });

}

if (venueInput) {

    venueInput.addEventListener("input", function () {

        const venue =
            document.querySelector(".ticket-info .info-row:nth-child(3) .info-value");

        if (venue) {

            venue.textContent =
                this.value || "Unknown Venue";

        }

    });

}

if (zoneInput) {

    zoneInput.addEventListener("input", function () {

        const zone =
            document.querySelector(".ticket-info .info-row:nth-child(4) .info-value");

        if (zone) {

            zone.textContent =
                this.value || "General";

        }

    });

}

// =====================================================
// CUSTOM TICKET STATE
// =====================================================

const selectedSongs = [];

// =====================================================
// CUSTOM TICKET ELEMENTS
// =====================================================

const trackSearch = document.getElementById("track-search");
const trackResults = document.getElementById("track-results");
const selectedTracks = document.getElementById("selected-tracks");

// =====================================================
// TRACK SEARCH
// =====================================================

if (trackSearch && trackResults) {

    let debounce;

    trackSearch.addEventListener("input", function () {

        clearTimeout(debounce);

        const query = this.value.trim();

        if (query.length < 2) {

            trackResults.innerHTML = "";
            return;

        }

        debounce = setTimeout(() => {

            searchTracks(query);

        }, 300);

    });

}

// =====================================================
// SEARCH TRACKS
// =====================================================

async function searchTracks(query) {

    try {

        const response = await fetch(
            `/search_track?q=${encodeURIComponent(query)}`
        );

        const data = await response.json();

        renderTrackResults(data.tracks);

    }

    catch (error) {

        console.error("Track search failed:", error);

        trackResults.innerHTML =
            "<div class='search-error'>Something went wrong.</div>";

    }

}

// =====================================================
// RENDER TRACK RESULTS
// =====================================================

function renderTrackResults(tracks) {

    trackResults.innerHTML = "";

    if (!tracks || tracks.length === 0) {

        trackResults.innerHTML =
            "<div class='search-empty'>No tracks found.</div>";

        return;

    }

    tracks.forEach(track => {

        const item = document.createElement("div");

        item.className = "track-result";

        item.innerHTML = `
    <img src="${track.image}" class="track-thumb">

    <div class="track-info">

        <div class="track-name">

            ${track.name}

        </div>

        <div class="track-meta">

            ${track.artists} • ${track.duration}

        </div>

    </div>
`;
        item.addEventListener("click", () => {

            addSong(track);

        });

        trackResults.appendChild(item);

    });

}

// =====================================================
// ADD SONG
// =====================================================

function addSong(song) {

    // Prevent duplicate songs
    const alreadyAdded = selectedSongs.some(
        selected => selected.id === song.id
    );

    if (alreadyAdded) {
        return;
    }

    // Add to state
    selectedSongs.push(song);

    // Clear search
    trackSearch.value = "";
    trackResults.innerHTML = "";

    // Focus search again
    trackSearch.focus();

    // Update UI
    renderSelectedSongs();

    updateTicket();

}

// =====================================================
// RENDER SELECTED SONGS
// =====================================================

function renderSelectedSongs() {

    if (!selectedTracks) return;

    selectedTracks.innerHTML = "";

    if (selectedSongs.length === 0) {

        selectedTracks.innerHTML = `
            <div class="selected-empty">
                No songs selected.
            </div>
        `;

        return;

    }

    selectedSongs.forEach((song, index) => {

        const item = document.createElement("div");

        item.className = "selected-track";

        item.innerHTML = `
    <img src="${song.image}" class="track-thumb">

    <div class="selected-track-info">

        <div class="selected-track-name">

            ${song.name}

        </div>

        <div class="selected-track-artist">

            ${song.artists}

        </div>

    </div>

    <button
        class="remove-track"
        data-index="${index}"
        title="Remove Song"
    >
        ✕
    </button>
`;

        item.querySelector(".remove-track")
            .addEventListener("click", () => {

                removeSong(index);

            });

        selectedTracks.appendChild(item);

    });

}

// =====================================================
// REMOVE SONG
// =====================================================

function removeSong(index) {

    selectedSongs.splice(index, 1);

    renderSelectedSongs();

    updateTicket();

}

// =====================================================
// UPDATE TICKET
// =====================================================

function updateTicket() {

    updateTicketTracklist();

    updateAlbumCover();

    updateSongCount();

    updateDuration();

}
// =====================================================
// UPDATE TICKET TRACKLIST
// =====================================================

function updateTicketTracklist() {

    const tracklist = document.getElementById("ticket-tracklist");

    if (!tracklist) return;

    tracklist.innerHTML = "";

    if (selectedSongs.length === 0) {

        tracklist.innerHTML = `
            <div class="lineup-row">

                <span class="artist-no">--</span>

                <span class="artist">
                    Your songs will appear here
                </span>

            </div>
        `;

        return;

    }

    selectedSongs.forEach((song, index) => {

 tracklist.innerHTML += `
<div class="lineup-row">

    <span class="artist-no">

        ${String(index + 1).padStart(2, "0")}

    </span>

    <span class="artist">

        ${song.name}

    </span>

    <span class="track-duration">

        ${song.duration}

    </span>

</div>
`;
    });

}

// =====================================================
// UPDATE ALBUM COVER
// =====================================================

function updateAlbumCover() {

    const cover = document.getElementById("ticket-cover");
    const playlistName = document.getElementById("playlist-name");

    if (!cover || !playlistName) return;

    if (selectedSongs.length === 0) {

        cover.src = "/static/images/music-placeholder.png";

        playlistName.textContent =
            ticketTitleInput?.value || "My Playlist";

        return;

    }

    cover.src = selectedSongs[0].image;

    playlistName.textContent =
        ticketTitleInput?.value || "My Playlist";

}

// =====================================================
// UPDATE SONG COUNT
// =====================================================

function updateSongCount() {

    const coverCount = document.getElementById("playlist-song-count");
    const totalSongs = document.getElementById("ticket-total-songs");

    if (coverCount) {

        coverCount.textContent =
            `${selectedSongs.length} Song${selectedSongs.length === 1 ? "" : "s"}`;

    }

    if (totalSongs) {

        totalSongs.textContent = selectedSongs.length;

    }

}

// =====================================================
// UPDATE DURATION
// =====================================================

function updateDuration() {

    const durationElement =
        document.getElementById("ticket-total-duration");

    if (!durationElement) return;

    const totalMs = selectedSongs.reduce(
        (sum, song) => sum + song.duration_ms,
        0
    );

    const totalSeconds = Math.floor(totalMs / 1000);

    const minutes = Math.floor(totalSeconds / 60);
    const seconds = totalSeconds % 60;

    durationElement.textContent =
        `${minutes}:${String(seconds).padStart(2, "0")}`;

}

// =====================================================
// GENERATE CUSTOM TICKET
// =====================================================

// =====================================================
// CUSTOM PLAYLIST
// =====================================================

const customBtn = document.getElementById("create-custom-playlist-btn");

if (customBtn) {

    customBtn.addEventListener("click", generateCustomTicket);

}

// =====================================================
// TOP TRACKS PLAYLIST
// =====================================================

const tracksBtn = document.getElementById("create-tracks-playlist-btn");

if (tracksBtn) {

    tracksBtn.addEventListener("click", () => {

        const timeRange =
            document.querySelector('input[name="time_range"]:checked').value;

        const length =
            document.querySelector('input[name="length"]:checked').value;

        window.location.href =
            `/dashboard?metric=tracks&time_range=${timeRange}&length=${length}&create=playlist`;

    });

}

// =====================================================
// RECENTS PLAYLIST
// =====================================================

const recentsBtn = document.getElementById("create-recents-playlist-btn");

if (recentsBtn) {

    recentsBtn.addEventListener("click", () => {

        const length =
            document.querySelector('input[name="length"]:checked').value;

        window.location.href =
            `/dashboard?metric=recents&length=${length}&create=playlist`;

    });

}
// =====================================================
// GENERATE CUSTOM TICKET
// =====================================================

async function generateCustomTicket() {
    console.log("Create Playlist clicked");
    if (selectedSongs.length === 0) {

        alert("Please add at least one song.");

        return;

    }

    const payload = {

        ticket_title: ticketTitleInput.value.trim(),

        ticket_subtitle: ticketSubtitleInput.value.trim(),

        issued_to: issuedToInput.value.trim(),

        venue: venueInput.value.trim(),

        zone: zoneInput.value.trim(),

        songs: selectedSongs

    };

    customBtn.disabled = true;
    customBtn.textContent = "Creating Playlist...";

    try {

const response = await fetch("/generate_custom_ticket", {
    method: "POST",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify(payload)
});

const data = await response.json();

if (!data.success) {

    alert("Couldn't create playlist.");

    return;

}

// Show QR section
document.getElementById("qr-section").style.display = "block";

// Update QR
const qr = document.getElementById("ticket-qr");

qr.setAttribute('src', `data:image/png;base64,${data.qr_code}`);

await qr.decode().catch(() => {});

await new Promise(r => requestAnimationFrame(r));
// Change title
document.getElementById("qr-title").textContent =
    "OPEN PLAYLIST";

// Success state
customBtn.textContent =
    "✓ Playlist Created";

customBtn.disabled = true;

    }

    catch (error) {

        console.error(error);

        alert("Couldn't create playlist.");

    }

    finally {

       customBtn.disabled = false;
        customBtn.textContent =
            "🎵 Create Spotify Playlist";

    }

}