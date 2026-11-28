// Afro Manager: show the horizontal wordmark on the sign-in and password pages.
// Everywhere else Frappe shows the square app icon set in Website Settings.
(function () {
	var WORDMARK = "/assets/afromanager/images/logo.png";
	function showWordmark() {
		document.querySelectorAll("img.app-logo").forEach(function (img) {
			if (img.dataset.afroWordmark) return;
			img.dataset.afroWordmark = "1";
			img.src = WORDMARK;
			img.alt = "Afro Manager";
			img.classList.add("afro-wordmark");
		});
	}
	if (document.readyState === "loading") {
		document.addEventListener("DOMContentLoaded", showWordmark);
	} else {
		showWordmark();
	}
})();
