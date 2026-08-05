/* ==========================================
                ECHO THEME ENGINE
========================================== */


/* ==========================================
                DOM ELEMENTS
========================================== */

const ticket = document.getElementById("ticket");

const themeButtons = document.querySelectorAll(".theme-btn");

const appearanceModes = document.querySelectorAll(
    'input[name="appearance-mode"]'
);

const gradientControls =
    document.getElementById("gradient-controls");

const primaryColor =
    document.getElementById("primary-color");

const secondaryColor =
    document.getElementById("secondary-color");


/* ==========================================
                THEME CACHE
========================================== */

const themeCache = {};

/* ==========================================
                LOAD THEME
========================================== */

async function loadTheme(themeName) {

    // Return cached theme if already loaded
    if (themeCache[themeName]) {

        applyTheme(themeCache[themeName], themeName);
        return;

    }

    try {

        const response = await fetch(
            `/static/themes/${themeName}/config.json`
        );

        if (!response.ok) {

            throw new Error(
                `Failed to load theme: ${themeName}`
            );

        }

        const config = await response.json();

        // Store in cache
        themeCache[themeName] = config;

        applyTheme(config, themeName);

    }

    catch (error) {

        console.error(error);

    }

}

/* ==========================================
                APPLY THEME
========================================== */

function applyTheme(config, themeName) {

    /* -------------------------
        Active Button
    ------------------------- */

    themeButtons.forEach(button =>
        button.classList.remove("active")
    );

    document
        .querySelector(`[data-theme="${themeName}"]`)
        ?.classList.add("active");


    /* -------------------------
        Colors
    ------------------------- */

    const root = document.documentElement;

    root.style.setProperty(
        "--ticket-primary",
        config.colors.primary
    );

    root.style.setProperty(
        "--ticket-secondary",
        config.colors.secondary
    );

    root.style.setProperty(
        "--ticket-text",
        config.colors.text
    );

    root.style.setProperty(
        "--ticket-subtext",
        config.colors.subtext
    );

    root.style.setProperty(
        "--ticket-border",
        config.colors.border
    );

    root.style.setProperty(
        "--ticket-divider",
        config.colors.divider
    );

    root.style.setProperty(
        "--ticket-accent",
        config.colors.accent
    );

    root.style.setProperty(
        "--qr-border",
        config.colors.qrBorder
    );


    /* -------------------------
        Fonts
    ------------------------- */

root.style.setProperty(
    "--font-hero",
    `"${config.font.hero}", sans-serif`
);

root.style.setProperty(
    "--font-heading",
    `"${config.font.heading}", sans-serif`
);

root.style.setProperty(
    "--font-subtitle",
    `"${config.font.subtitle}", sans-serif`
);

root.style.setProperty(
    "--font-body",
    `"${config.font.body}", sans-serif`
);

root.style.setProperty(
    "--font-label",
    `"${config.font.label}", monospace`
);

root.style.setProperty(
    "--font-pill",
    `"${config.font.pill}", sans-serif`
);

root.style.setProperty(
    "--ticket-qr-frame",
    `url("/static/themes/${themeName}/${config.assets.qrFrame}")`
);

root.style.setProperty(
    "--ticket-border-image",
    `url("/static/themes/${themeName}/${config.assets.border}")`
);

    /* -------------------------
        Effects
    ------------------------- */

    root.style.setProperty(
        "--ticket-radius",
        `${config.effects.borderRadius}px`
    );

    const spotifyLogo = document.querySelector(".spotify-logo");

if (spotifyLogo) {

    if (themeName === "midnight") {

        spotifyLogo.src = "/static/images/spotify-white.png";

    } else {

        spotifyLogo.src = "/static/images/spotify-black.webp";

    }

}
const timelineLine = document.querySelector(".timeline-line");
const timelineDot = document.querySelector(".timeline-dot");

if (themeName === "midnight") {

    if (timelineLine) {
        timelineLine.style.background = "#fff";
    }

    if (timelineDot) {
        timelineDot.style.background = "#fff";
        timelineDot.style.border = "2px solid #fff"; // optional
    }

} else {

    if (timelineLine) {
        timelineLine.style.background = "#111";
    }

    if (timelineDot) {
        timelineDot.style.background = "#111";
        timelineDot.style.border = "2px solid #111"; // optional
    }

}


}

/* ==========================================
            THEME BUTTON EVENTS
========================================== */

themeButtons.forEach(button => {

    button.addEventListener("click", async () => {

        document.querySelector(
            'input[value="theme"]'
        ).checked = true;

        gradientControls.style.display = "none";

        const themeName = button.dataset.theme;

        await loadTheme(themeName);

    });

});

/* ==========================================
            APPEARANCE MODE
========================================== */

appearanceModes.forEach(mode => {

    mode.addEventListener("change", async () => {

        if (mode.value === "theme") {

            gradientControls.style.display = "none";

            const active =
                document.querySelector(".theme-btn.active");

            if (active) {

                await loadTheme(active.dataset.theme);

            }

            else{

                await loadTheme("sakura");

            }

        }

        else{

    gradientControls.style.display = "block";

    resetToDefaultTheme();

    applyGradient();

}

    });

});

function resetToDefaultTheme() {

    const root = document.documentElement;

    /* ---------- Fonts ---------- */

    root.style.setProperty("--font-hero", `"Gothic_A1", sans-serif`);
    root.style.setProperty("--font-heading", `"Inter", sans-serif`);
    root.style.setProperty("--font-subtitle", `"Inter", sans-serif`);
    root.style.setProperty("--font-body", `"Inter", sans-serif`);
    root.style.setProperty("--font-label", `"IBM Plex Mono", monospace`);
    root.style.setProperty("--font-pill", `"Inter", sans-serif`);

    /* ---------- Default Colors ---------- */

    root.style.setProperty("--ticket-text", "#111111");
    root.style.setProperty("--ticket-subtext", "#000000");

    root.style.setProperty("--ticket-border", "#000000");
    root.style.setProperty("--ticket-divider", "#000000");

    root.style.setProperty("--ticket-accent", "#000000");

    root.style.setProperty("--qr-border", "#000000");

    /* ---------- Effects ---------- */

    root.style.setProperty("--ticket-radius", "20px");
    // Default Logo
    const spotifyLogo = document.querySelector(".spotify-logo");

    if (spotifyLogo) {
        spotifyLogo.src = "/static/images/spotify-black.webp";
    }
    /* ---------- Future Assets ---------- */

    root.style.setProperty("--ticket-border-image", "none");
    root.style.setProperty("--ticket-decoration", "none");
    root.style.setProperty("--ticket-decoration-secondary", "none");
    root.style.setProperty("--ticket-qr-frame", "none");

    themeButtons.forEach(button =>
        button.classList.remove("active")
    );

}
/* ==========================================
            APPLY GRADIENT
========================================== */

function applyGradient() {

    if (
        !document.querySelector(
            'input[value="gradient"]'
        ).checked
    ) return;

    const root = document.documentElement;

    root.style.setProperty(
        "--ticket-primary",
        primaryColor.value
    );

    root.style.setProperty(
        "--ticket-secondary",
        secondaryColor.value
    );

}
/* ==========================================
            LIVE GRADIENT
========================================== */

primaryColor.addEventListener(
    "input",
    applyGradient
);

secondaryColor.addEventListener(
    "input",
    applyGradient
);
// default 
loadTheme("sakura");