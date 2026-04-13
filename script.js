console.log("JS LOADED");

const skillList = [
    "python", "sql", "machinelearning", "html", "css", "javascript",
    "react", "aws", "docker", "kubernetes", "linux", "java",
    "flutter", "android", "ios", "security", "networking"
];

function loadSkills() {
    const selects = ["skill1", "skill2", "skill3"];

    selects.forEach(id => {
        const select = document.getElementById(id);

        const defaultOption = document.createElement("option");
        defaultOption.value = "";
        defaultOption.textContent = "Select Skill";
        select.appendChild(defaultOption);

        skillList.forEach(skill => {
            const option = document.createElement("option");
            option.value = skill;
            option.textContent = skill;
            select.appendChild(option);
        });
    });
}

window.onload = loadSkills;

async function getRecommendation() {
    const skills = [
        document.getElementById("skill1").value,
        document.getElementById("skill2").value,
        document.getElementById("skill3").value
    ];

    if (skills.some(skill => skill === "")) {
        alert("Please select all skills");
        return;
    }

    const response = await fetch("http://127.0.0.1:5000/recommend", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ skills })
    });

    const data = await response.json();

    let output = "";

    data.forEach(item => {
        const percent = (item.score * 100).toFixed(1);

        output += `
            <div class="card">
                <div class="role">${item.role}</div>
                <div class="match">${percent}% match</div>
                <div class="skills">
                    Matched Skills: ${item.matched_skills.join(", ") || "None"}
                </div>
            </div>
        `;
    });

    document.getElementById("result").innerHTML = output;
}