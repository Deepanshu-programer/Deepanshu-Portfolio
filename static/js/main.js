
// MOBILE NAVIGATION

const menuToggle = document.getElementById("menuToggle");
const navMenu = document.getElementById("navMenu");

menuToggle.addEventListener("click", function () {

    navMenu.classList.toggle("open");

    if (navMenu.classList.contains("open")) {
        menuToggle.innerHTML =
            '<i class="fa-solid fa-xmark"></i>';
    } else {
        menuToggle.innerHTML =
            '<i class="fa-solid fa-bars"></i>';
    }

});


// CLOSE MENU AFTER CLICKING A LINK

document.querySelectorAll("#navMenu a").forEach(link => {

    link.addEventListener("click", function () {

        navMenu.classList.remove("open");

        menuToggle.innerHTML =
            '<i class="fa-solid fa-bars"></i>';

    });

});


// AUTOMATIC COPYRIGHT YEAR

document.getElementById("year").textContent =
    new Date().getFullYear();


// SCROLL REVEAL ANIMATION

const observer = new IntersectionObserver(entries => {

    entries.forEach(entry => {

        if (entry.isIntersecting) {

            entry.target.style.opacity = "1";
            entry.target.style.transform = "translateY(0)";

            observer.unobserve(entry.target);

        }

    });

}, { threshold: 0.15 });

document.querySelectorAll(
    ".education-card, .skill-card, .project-card, .certificate-card"
).forEach(element => {

    element.style.opacity = "0";
    element.style.transform = "translateY(25px)";
    element.style.transition = "all 0.6s ease";

    observer.observe(element);

});
