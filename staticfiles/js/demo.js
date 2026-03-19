/* =============================================
   DEMO.JS — Portfolio Scripts
   ============================================= */

// ---------- Welcome Screen ----------
// Guaranteed fallback: always hide welcome screen after 5.5s no matter what
setTimeout(function () {
    var screen = document.getElementById('welcome-screen');
    if (screen) screen.style.display = 'none';
}, 5500);

document.addEventListener("DOMContentLoaded", function () {

    var moon = document.querySelector('.moon');
    var letters = document.querySelectorAll('.welcome-message span');
    var screen = document.getElementById('welcome-screen');

    if (moon && letters.length && screen) {
        var animationDuration = 4; // seconds
        var letterRevealDelay = animationDuration / letters.length;

        // Reveal letters as moon crosses them
        letters.forEach(function (letter, index) {
            setTimeout(function () {
                letter.style.opacity = '1';
            }, index * letterRevealDelay * 1000);
        });

        // Fade out moon
        setTimeout(function () {
            moon.style.animation = 'moonFadeOut 0.5s forwards';
        }, animationDuration * 1000);

        // Hide welcome screen with fade
        setTimeout(function () {
            screen.style.transition = 'opacity 0.5s ease';
            screen.style.opacity = '0';
            setTimeout(function () {
                screen.style.display = 'none';
            }, 500);
        }, (animationDuration + 0.3) * 1000);

    } else {
        // If elements not found, hide immediately
        if (screen) screen.style.display = 'none';
    }

    // ---------- Phone Popup ----------
    window.showPopup = function () {
        var popup = document.getElementById("popup");
        if (popup) popup.classList.add("show");
    };

    window.closePopup = function () {
        var popup = document.getElementById("popup");
        if (popup) popup.classList.remove("show");
    };

    // Close popup when clicking outside
    document.addEventListener("click", function (e) {
        var popup = document.getElementById("popup");
        if (popup && popup.classList.contains("show") && e.target === popup) {
            popup.classList.remove("show");
        }
    });

    // ---------- Navbar: Auto-close on mobile ----------
    var navLinks = document.querySelectorAll(".navbar-nav .nav-link");
    var navbarCollapse = document.querySelector(".navbar-collapse");

    navLinks.forEach(function (link) {
        link.addEventListener("click", function () {
            if (window.innerWidth < 992 && navbarCollapse) {
                navbarCollapse.classList.remove("show");
            }
        });
    });

    // ---------- Flip Card ----------
    window.toggleFlip = function () {
        var flipCard = document.getElementById("flipCard");
        if (flipCard) flipCard.classList.toggle("flipped");
    };

    var flipCard = document.getElementById('flipCard');
    if (flipCard) {
        flipCard.addEventListener('click', function () {
            var heading = document.querySelector('.cool-animated-heading');
            if (heading) {
                heading.classList.remove('cool-animated-heading');
                void heading.offsetWidth; // reflow
                heading.classList.add('cool-animated-heading');
            }
        });
    }

    // ---------- Active Nav Link on Scroll ----------
    var sections = document.querySelectorAll("section[id]");
    var navLinksList = document.querySelectorAll(".nav-link");

    var observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            var id = entry.target.id;
            var navLink = document.querySelector('.nav-link[href="#' + id + '"]');
            if (entry.isIntersecting) {
                navLinksList.forEach(function (link) { link.classList.remove("active"); });
                if (navLink) navLink.classList.add("active");
            }
        });
    }, { root: null, threshold: 0.5 });

    sections.forEach(function (section) { observer.observe(section); });

}); // end DOMContentLoaded
