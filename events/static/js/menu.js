(function () {
    const burger = document.getElementById("burger");
    const menu = document.getElementById("menu");
    if (!burger || !menu) return;

    function setOpen(open) {
        menu.classList.toggle("ouvert", open);
        burger.classList.toggle("actif", open);
        burger.setAttribute("aria-expanded", String(open));
        burger.setAttribute("aria-label", open ? "Fermer le menu" : "Ouvrir le menu");
    }

    burger.addEventListener("click", () => {
        setOpen(!menu.classList.contains("ouvert"));
    });

    // Fermer au clic sur un lien
    menu.querySelectorAll("a").forEach((lien) => {
        lien.addEventListener("click", () => setOpen(false));
    });

    // Fermer avec Échap
    document.addEventListener("keydown", (e) => {
        if (e.key === "Escape") setOpen(false);
    });

    // Réinitialiser si on repasse en grand écran
    window.matchMedia("(min-width: 769px)").addEventListener("change", (e) => {
        if (e.matches) setOpen(false);
    });
})();