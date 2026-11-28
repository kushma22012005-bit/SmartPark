
document.addEventListener("DOMContentLoaded", function () {

    // ==================================================
    // SECTION NAVIGATION
    // ==================================================

    const navLinks = document.querySelectorAll(".nav-link[data-section]");
    const sections = document.querySelectorAll(".content-section");
    const sectionLinks = document.querySelectorAll(".section-link");

    function showSection(sectionId) {
        sections.forEach(section => {
            section.classList.remove("active");
        });

        navLinks.forEach(link => {
            link.classList.remove("active");
        });

        const target = document.getElementById(sectionId);

        if (target) {
            target.classList.add("active");
        }

        const activeLink = document.querySelector(
            `.nav-link[data-section="${sectionId}"]`
        );

        if (activeLink) {
            activeLink.classList.add("active");
        }

        window.scrollTo({
            top: 0,
            behavior: "smooth"
        });
    }

    navLinks.forEach(link => {
        link.addEventListener("click", function (event) {
            event.preventDefault();

            const sectionId = this.dataset.section;
            showSection(sectionId);

            history.replaceState(null, "", "#" + sectionId);
        });
    });

    sectionLinks.forEach(link => {
        link.addEventListener("click", function (event) {
            event.preventDefault();

            const sectionId = this.getAttribute("href").replace("#", "");

            showSection(sectionId);

            history.replaceState(null, "", "#" + sectionId);
        });
    });

    // Load a section directly from the URL
    const initialSection = window.location.hash.replace("#", "");

    if (initialSection && document.getElementById(initialSection)) {
        showSection(initialSection);
    }


    // ==================================================
    // THEME SWITCHER
    // ==================================================

    const themeButtons = document.querySelectorAll(".theme-btn");

    function applyTheme(theme) {
        document.body.setAttribute("data-theme", theme);

        themeButtons.forEach(button => {
            button.classList.toggle(
                "active",
                button.dataset.theme === theme
            );
        });

        try {
            localStorage.setItem("smartpark-theme", theme);
        } catch (error) {
            console.log("Theme storage unavailable.");
        }
    }

    let savedTheme = "default";

    try {
        savedTheme = localStorage.getItem("smartpark-theme") || "default";
    } catch (error) {
        savedTheme = "default";
    }

    applyTheme(savedTheme);

    themeButtons.forEach(button => {
        button.addEventListener("click", function () {
            applyTheme(this.dataset.theme);
        });
    });


    // ==================================================
    // PARKING SLOT FILTER
    // ==================================================

    const filterButtons = document.querySelectorAll(".filter-btn");
    const parkingSlots = document.querySelectorAll(".parking-slot");

    filterButtons.forEach(button => {

        button.addEventListener("click", function () {

            const selectedFilter = this.dataset.filter;

            filterButtons.forEach(btn => {
                btn.classList.remove("active");
            });

            this.classList.add("active");

            parkingSlots.forEach(slot => {

                const vehicleType = slot.dataset.type;

                if (
                    selectedFilter === "All" ||
                    vehicleType === selectedFilter
                ) {
                    slot.style.display = "";
                } else {
                    slot.style.display = "none";
                }

            });

        });

    });


    // ==================================================
    // VEHICLE RECORD SEARCH
    // ==================================================

    const searchInput = document.getElementById("vehicleSearch");
    const recordRows = document.querySelectorAll(
        "#vehicleTableBody tr[data-search]"
    );
    const recordCount = document.getElementById("recordCount");

    if (searchInput) {

        searchInput.addEventListener("input", function () {

            const searchValue = this.value.toLowerCase().trim();
            let visibleRecords = 0;

            recordRows.forEach(row => {

                const vehicleNumber = (
                    row.dataset.search || ""
                ).toLowerCase();

                const matches = vehicleNumber.includes(searchValue);

                row.style.display = matches ? "" : "none";

                if (matches) {
                    visibleRecords++;
                }

            });

            if (recordCount) {
                recordCount.textContent =
                    visibleRecords + " vehicle(s)";
            }

        });

    }


    // ==================================================
    // VEHICLE NUMBER FORMAT
    // ==================================================

    const entryVehicleNumber = document.getElementById(
        "entryVehicleNumber"
    );

    const exitVehicleNumber = document.getElementById(
        "exitVehicleNumber"
    );

    function formatVehicleNumber(input) {

        if (!input) return;

        input.addEventListener("input", function () {

            this.value = this.value
                .toUpperCase()
                .replace(/\s+/g, "");

        });

    }

    formatVehicleNumber(entryVehicleNumber);
    formatVehicleNumber(exitVehicleNumber);


    // ==================================================
    // VEHICLE ENTRY CONFIRMATION
    // ==================================================

    const entryForm = document.getElementById("entryForm");

    if (entryForm) {

        entryForm.addEventListener("submit", function (event) {

            const vehicleNumber = entryVehicleNumber
                ? entryVehicleNumber.value.trim()
                : "";

            const vehicleTypeElement = document.getElementById(
                "entryVehicleType"
            );

            const vehicleType = vehicleTypeElement
                ? vehicleTypeElement.value
                : "";

            if (!vehicleNumber || !vehicleType) {
                return;
            }

            const confirmed = confirm(
                "Confirm vehicle entry?\n\n" +
                "Vehicle: " + vehicleNumber + "\n" +
                "Type: " + vehicleType
            );

            if (!confirmed) {
                event.preventDefault();
            }

        });

    }


    // ==================================================
    // VEHICLE EXIT CONFIRMATION
    // ==================================================

    const exitForm = document.getElementById("exitForm");

    if (exitForm) {

        exitForm.addEventListener("submit", function (event) {

            const vehicleNumber = exitVehicleNumber
                ? exitVehicleNumber.value.trim()
                : "";

            if (!vehicleNumber) {
                return;
            }

            const confirmed = confirm(
                "Confirm vehicle exit?\n\n" +
                "Vehicle: " + vehicleNumber + "\n\n" +
                "Parking fee will be calculated."
            );

            if (!confirmed) {
                event.preventDefault();
            }

        });

    }


    // ==================================================
    // LIVE CLOCK
    // ==================================================

    const currentDateElement = document.getElementById("currentDate");
    const currentTimeElement = document.getElementById("currentTime");

    function updateClock() {

        const now = new Date();

        if (currentDateElement) {
            currentDateElement.textContent = now.toLocaleDateString(
                "en-IN",
                {
                    weekday: "short",
                    day: "2-digit",
                    month: "short",
                    year: "numeric"
                }
            );
        }

        if (currentTimeElement) {
            currentTimeElement.textContent = now.toLocaleTimeString(
                "en-IN",
                {
                    hour: "2-digit",
                    minute: "2-digit",
                    second: "2-digit"
                }
            );
        }

    }

    updateClock();
    setInterval(updateClock, 1000);


    // ==================================================
    // DASHBOARD COUNTERS
    // ==================================================

    function updateDashboardStats() {

        const slots = document.querySelectorAll(".parking-slot");

        const total = slots.length;

        const occupied = document.querySelectorAll(
            ".parking-slot.occupied"
        ).length;

        const available = total - occupied;

        const percentage = total > 0
            ? Math.round((occupied / total) * 100)
            : 0;

        const totalSlotsElement = document.getElementById("totalSlots");
        const occupiedSlotsElement = document.getElementById("occupiedSlots");
        const availableSlotsElement = document.getElementById("availableSlots");
        const occupancyValueElement = document.getElementById("occupancyValue");
        const heroOccupancyElement = document.getElementById("heroOccupancy");
        const heroAvailableElement = document.getElementById("heroAvailable");
        const legendOccupiedElement = document.getElementById("legendOccupied");
        const legendAvailableElement = document.getElementById("legendAvailable");
        const occupancyRingElement = document.getElementById("occupancyRing");

        if (totalSlotsElement) {
            totalSlotsElement.textContent = total;
        }

        if (occupiedSlotsElement) {
            occupiedSlotsElement.textContent = occupied;
        }

        if (availableSlotsElement) {
            availableSlotsElement.textContent = available;
        }

        if (occupancyValueElement) {
            occupancyValueElement.textContent = percentage + "%";
        }

        if (heroOccupancyElement) {
            heroOccupancyElement.textContent = percentage + "%";
        }

        if (heroAvailableElement) {
            heroAvailableElement.textContent = available;
        }

        if (legendOccupiedElement) {
            legendOccupiedElement.textContent = occupied;
        }

        if (legendAvailableElement) {
            legendAvailableElement.textContent = available;
        }

        if (occupancyRingElement) {
            occupancyRingElement.style.background =
                `conic-gradient(
                    var(--blue) ${percentage * 3.6}deg,
                    rgba(96, 117, 170, .12) ${percentage * 3.6}deg
                )`;
        }

    }

    updateDashboardStats();


    // ==================================================
    // VEHICLE RECORD COUNT
    // ==================================================

    if (recordCount && !searchInput) {
        recordCount.textContent =
            recordRows.length + " vehicle(s)";
    }


    // ==================================================
    // 3D CARD POINTER EFFECT
    // ==================================================

    const cards = document.querySelectorAll(
        ".stat-card, .parking-slot"
    );

    cards.forEach(card => {

        card.addEventListener("mousemove", function (event) {

            if (window.innerWidth < 768) return;

            const rect = card.getBoundingClientRect();

            const x = event.clientX - rect.left;
            const y = event.clientY - rect.top;

            const centerX = rect.width / 2;
            const centerY = rect.height / 2;

            const rotateY = ((x - centerX) / centerX) * 4;
            const rotateX = ((centerY - y) / centerY) * 4;

            card.style.transform =
                `perspective(800px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) translateY(-3px)`;

        });

        card.addEventListener("mouseleave", function () {
            card.style.transform = "";
        });

    });


    // ==================================================
    // INITIAL PAGE
    // ==================================================

    console.log("SmartPark system initialized successfully.");

});
