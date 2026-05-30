const movieRow = document.querySelector(".movie-row");
const leftBtn = document.querySelector(".scroll-btn.left");
const rightBtn = document.querySelector(".scroll-btn.right");
const faqItems = document.querySelectorAll(".faq-item");
const getStartedBtns = document.querySelectorAll(".get-started-btn");
const emailInputs = document.querySelectorAll(".email-input");
const signInBtn = document.getElementById("signInBtn");
const hamburger = document.getElementById("hamburger");
const mobileMenu = document.getElementById("mobileMenu");
const fadeSections = document.querySelectorAll(".fade-section");

if (rightBtn && movieRow) {
  rightBtn.addEventListener("click", () => {
    movieRow.scrollBy({
      left: 600,
      behavior: "smooth"
    });
  });
}

if (hamburger && mobileMenu) {
  hamburger.addEventListener("click", function () {
    if (mobileMenu.style.display === "flex") {
      mobileMenu.style.display = "none";
    } else {
      mobileMenu.style.display = "flex";
    }
  });
}

faqItems.forEach(item => {
  const question = item.querySelector(".faq-question");
  const icon = item.querySelector(".icon");

  question.addEventListener("click", () => {

    faqItems.forEach(otherItem => {
      if (otherItem !== item) {
        otherItem.classList.remove("active");
        otherItem.querySelector(".icon").textContent = "+";
      }
    });

    item.classList.toggle("active");

    if (item.classList.contains("active")) {
      icon.textContent = "×";
    } else {
      icon.textContent = "+";
    }
  });
});

if (signInBtn) {

  signInBtn.addEventListener("click", function () {

    window.location.href = "/login";

  });

}

emailInputs.forEach((input, index) => {
  input.addEventListener("keypress", function (event) {
    if (event.key === "Enter") {
      getStartedBtns[index].click();
    }
  });
});

if (hamburger && mobileMenu) {

  hamburger.addEventListener("click", function () {

    if (mobileMenu.style.display === "flex") {
      mobileMenu.style.display = "none";
    } else {
      mobileMenu.style.display = "flex";
    }

  });

}

const observer = new IntersectionObserver(entries => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add("show");
    }
  });
}, {
  threshold: 0.15
});

fadeSections.forEach(section => {
  observer.observe(section);
});

const watchlistButtons = document.querySelectorAll(".watchlist-btn");

watchlistButtons.forEach(button => {
  button.addEventListener("click", async function () {
    const movieTitle = this.dataset.movie;
    const response = await fetch(
      `/add_to_watchlist/${movieTitle}`,
      {
        method: "POST"
      }
    );

    const data = await response.json();

    if (data.status === "added") {
      this.textContent = "✓ Added";
      this.classList.add("added-btn");
    }

    else if (data.status === "removed") {
      this.textContent = "+ Watchlist";
      this.classList.remove("added-btn");
    }
  });

});

document.querySelectorAll(
    ".watchlist-btn"
).forEach(button => {

    const added =
    button.dataset.added;

    if (
        added === "true"
    ) {

        button.innerHTML =
        "✓ Added";

        button.classList.add(
            "added-btn"
        );
    }

    button.addEventListener(
        "click",
        function () {
            this.innerHTML =
            "✓ Added";
            this.classList.add("added-btn"
            );
        }
    );
});

document.querySelectorAll(
    ".favorite-btn"
).forEach(button => {
    button.addEventListener(
        "click",
        function () {
            this.innerHTML ="❤️ Added";
            this.style.background ="#ff2d55";

        }
    );

});