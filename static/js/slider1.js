

// slider

const messages = [
    "Vavaka sy \n fiainam-bavaka",
    "Milona amin'ny \n Fanahy Masina",
    "Miaina ny tenin'\n Andriamanitra",
    "Kristiana misy \n fiatraikany",
    "Mifampisintona \n amin'ny tsara",
    "Velona ho \n an'i Kristy",
    "Ho Fanjakan'\n Andriamanitra",
    "Hotahiana \n ety an-tany", 
    "Hotahiana ka hatrany \n an-danitra",
    "Fitahiana \n ho an'ny hafa ",
    "Tsy manambany\n ny hafa",
    "Tsy manambony\n tena",
    "Manaja ary \n mifanaja",
    "Mandresy ny fanahin'ny \n fahantrana",
    "Kristiana \n mamoa",
    "Kristiana \n mamafy voa tsara",
];


let currentIndex = 0;

const sliderText = document.getElementById("sliderText");

function changeText() {

    // Faire disparaître le texte actuel
    sliderText.classList.add("fade-out");

    setTimeout(() => {

        // Passer au texte suivant
        currentIndex = (currentIndex + 1) % messages.length;

        sliderText.textContent = messages[currentIndex];

        // Préparer la nouvelle apparition
        sliderText.style.transition = "none";
        sliderText.style.transform = "translateY(20px)";
        sliderText.style.opacity = "0";

        // Réactiver la transition
        requestAnimationFrame(() => {
            requestAnimationFrame(() => {
                sliderText.style.transition = "";
                sliderText.classList.remove("fade-out");
                sliderText.style.transform = "translateY(0)";
                sliderText.style.opacity = "10";
            });
        });

    }, 3800);
}

// Changement toutes les 5 secondes
setInterval(changeText, 5000);
