const downloadBtn = document.getElementById("download-btn");

downloadBtn.addEventListener("click", () => {

    const ticket = document.querySelector(".ticket");

    html2canvas(ticket, {
        scale: 3,
        useCORS: true,
        allowTaint: false,
        backgroundColor: null,
        onclone: (clonedDoc) => {

            const clonedImages = clonedDoc.querySelectorAll("img");
            const originalImages = ticket.querySelectorAll("img");

            clonedImages.forEach((clonedImg, index) => {

                const originalImg = originalImages[index];

                if (
                    originalImg &&
                    originalImg.src &&
                    originalImg.src.startsWith("data:")
                ) {

                    const canvas = clonedDoc.createElement("canvas");

                    canvas.width =
                        originalImg.naturalWidth ||
                        originalImg.width ||
                        170;

                    canvas.height =
                        originalImg.naturalHeight ||
                        originalImg.height ||
                        170;

                    canvas.className = clonedImg.className;
                    canvas.style.cssText = clonedImg.style.cssText;

                    const ctx = canvas.getContext("2d");

                    ctx.drawImage(
                        originalImg,
                        0,
                        0,
                        canvas.width,
                        canvas.height
                    );

                    clonedImg.parentNode.replaceChild(canvas, clonedImg);

                }

            });

        }

    }).then(canvas => {

        const format = document.querySelector(
            'input[name="download-format"]:checked'
        ).value;

        const link = document.createElement("a");

        if (format === "png") {

            link.download = "echo-ticket.png";
            link.href = canvas.toDataURL("image/png");

        } else {

            link.download = "echo-ticket.jpg";
            link.href = canvas.toDataURL("image/jpeg", 0.98);

        }

        link.click();

    });

});