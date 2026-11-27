
// =====================================
// CAMPUSROUTE - JAVASCRIPT
// =====================================

// Mobile Navigation
function toggleCampusMenu() {
    const menu = document.getElementById("navLinks");

    if (menu) {
        menu.classList.toggle("show");
    }
}

// Route validation
document.addEventListener("DOMContentLoaded", function () {

    const routeForm = document.querySelector(
        'form[action*="/route"]'
    );

    if (routeForm) {

        routeForm.addEventListener("submit", function (event) {

            const source = document.getElementById("source");
            const destination = document.getElementById("destination");

            if (
                source &&
                destination &&
                source.value &&
                destination.value &&
                source.value === destination.value
            ) {
                event.preventDefault();

                alert(
                    "Please select two different campus locations."
                );
            }

        });
    }

    // Search input focus
    const searchInput = document.querySelector(
        'input[name="search"]'
    );

    if (searchInput) {
        searchInput.setAttribute(
            "autocomplete",
            "off"
        );
    }

});
