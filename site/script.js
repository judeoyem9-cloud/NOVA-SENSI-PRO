const profilesContainer = document.getElementById("profiles");
const searchInput = document.getElementById("search");

let profiles = [];

async function loadProfiles() {
    try {
        const response = await fetch("sensi.txt");

        if (!response.ok) {
            throw new Error("Could not load sensitivity pack");
        }

        const text = await response.text();

        profiles = text.trim().split(/\n\s*\n/).filter(Boolean);

        displayProfiles(profiles);
    } catch (error) {
        profilesContainer.textContent =
            "Unable to load profiles. Please run the website through a local server.";
    }
}

function displayProfiles(items) {
    profilesContainer.innerHTML = "";

    items.forEach((profile, index) => {
        const card = document.createElement("div");
        card.className = "profile-card";

        const heading = document.createElement("h3");
        heading.textContent = "NOVA PROFILE " + (index + 1);

        const details = document.createElement("pre");
        details.textContent = profile;

        const button = document.createElement("button");
        button.textContent = "COPY PROFILE";

        button.addEventListener("click", async () => {
            try {
                await navigator.clipboard.writeText(profile);
                button.textContent = "COPIED!";
                setTimeout(() => button.textContent = "COPY PROFILE", 1500);
            } catch {
                button.textContent = "COPY FAILED";
            }
        });

        card.append(heading, details, button);
        profilesContainer.appendChild(card);
    });
}

searchInput.addEventListener("input", () => {
    const query = searchInput.value.toLowerCase();

    displayProfiles(
        profiles.filter(profile => profile.toLowerCase().includes(query))
    );
});

loadProfiles();
