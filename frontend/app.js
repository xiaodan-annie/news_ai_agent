console.log("app.js loaded");
//const API_URL = "http://localhost:8000/news";
const BASE_URL = "https://news-ai-agent-zlxp.onrender.com";  //"http://127.0.0.1:8000";
const API_URL = `${BASE_URL}/news`;

let articles = [];

async function loadNews() {

    try {

        console.log("Loading...");

        const res = await fetch(API_URL);

        console.log("Status:", res.status);

        const data = await res.json();

        console.log(data);

        articles = data.articles || [];

        document.getElementById("updated").innerHTML =
            data.timestamp || "";

        populateFilters();

        render();

    } catch (err) {

        console.error("Fetch error:", err);
    }
}

function populateFilters() {

    const select =
        document.getElementById("categoryFilter");

    const categories = [
        ...new Set(
            articles.map(a => a.category)
        )
    ];

    select.innerHTML =
        '<option value="all">All Categories</option>';

    categories.forEach(c => {

        select.innerHTML +=
            `<option value="${c}">${c}</option>`;
    });
}

function render() {

    const category =
        document.getElementById("categoryFilter").value;

    const filtered = articles.filter(a =>

        category === "all" ||
        a.category === category
    );

    const news =
        document.getElementById("news");

    news.innerHTML = "";

    filtered.forEach(article => {

        let importance = article.score || 0;

        news.innerHTML += `

        <div class="card">

            <h3>${article.title}</h3>

            <p>${article.summary}</p>

            <p>
                Category:
                ${article.category}
            </p>

            <p>
                Impact:
                ${article.impact}
            </p>

            <p>
                Importance:
                ${importance}
            </p>

            <a href="${article.link}"
               target="_blank">
               Read More
            </a>

        </div>
        `;
    });
}

document
.getElementById("categoryFilter")
.addEventListener("change", render);

loadNews();
setInterval(loadNews, 30000);


async function refreshNews() {

    console.log("Refreshing...");

    try {

        const response = await fetch(
            //"http://127.0.0.1:8000/refresh",
            `${BASE_URL}/refresh`,
            {
                method: "POST"
            }
        );

        console.log(
            "Refresh response:",
            response.status
        );

        setTimeout(loadNews, 10000);

    } catch (err) {

        console.error(
            "Refresh error:",
            err
        );
    }
}
