const ticket = document.getElementById("ticket");

const themeButtons = document.querySelectorAll(".theme-btn");

const appearanceModes = document.querySelectorAll(
    'input[name="appearance-mode"]'
);

const gradientControls = document.getElementById("gradient-controls");

const primaryColor = document.getElementById("primary-color");
const secondaryColor = document.getElementById("secondary-color");


/* ------------------------------
   Reset Appearance
--------------------------------*/

function resetAppearance() {

    ticket.classList.remove(
        "ticket-sakura",
        "ticket-ocean",
        "ticket-midnight",
        "ticket-spotify"
    );

    ticket.style.background = "";

    themeButtons.forEach(btn =>
        btn.classList.remove("active")
    );

}


/* ------------------------------
   Apply Theme
--------------------------------*/

function applyTheme(theme) {

    resetAppearance();

    ticket.classList.add(`ticket-${theme}`);

    document
        .querySelector(`[data-theme="${theme}"]`)
        ?.classList.add("active");

}


/* ------------------------------
   Apply Gradient
--------------------------------*/

function applyGradient() {

    resetAppearance();

    ticket.style.background = `linear-gradient(
        135deg,
        ${primaryColor.value},
        ${secondaryColor.value}
    )`;

}


/* ------------------------------
   Theme Buttons
--------------------------------*/

themeButtons.forEach(button => {

    button.addEventListener("click", () => {

        document.querySelector(
            'input[value="theme"]'
        ).checked = true;

        gradientControls.style.display = "none";

        applyTheme(button.dataset.theme);

    });

});


/* ------------------------------
   Appearance Mode
--------------------------------*/

appearanceModes.forEach(mode => {

    mode.addEventListener("change", () => {

        if (mode.value === "theme") {

            gradientControls.style.display = "none";

            const active =
                document.querySelector(".theme-btn.active");

            if (active) {

                applyTheme(active.dataset.theme);

            }
            else{

                applyTheme("sakura");

            }

        }

        else{

            gradientControls.style.display = "block";

            applyGradient();

        }

    });

});


/* ------------------------------
   Live Gradient
--------------------------------*/

primaryColor.addEventListener(
    "input",
    applyGradient
);

secondaryColor.addEventListener(
    "input",
    applyGradient
);


/* ------------------------------
   Default Theme
--------------------------------*/

applyTheme("sakura");