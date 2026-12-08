/* Cheap Boost — interactions */

// Numéro WhatsApp de l'agence (format international, sans +).
// À remplacer par le numéro réel avant la mise en ligne.
const WHATSAPP_NUMBER = "213000000000";

// ---------- Menu mobile ----------
const navToggle = document.getElementById("navToggle");
const nav = document.getElementById("nav");

navToggle.addEventListener("click", () => {
  const open = nav.classList.toggle("open");
  navToggle.setAttribute("aria-expanded", String(open));
  navToggle.setAttribute("aria-label", open ? "Fermer le menu" : "Ouvrir le menu");
});

nav.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    nav.classList.remove("open");
    navToggle.setAttribute("aria-expanded", "false");
  });
});

// ---------- Reveal au scroll ----------
const revealTargets = document.querySelectorAll(
  ".cod-step, .offer-card, .pack-card, .module, .timeline-item, .faq-item, .num, .principles"
);
revealTargets.forEach((el) => el.classList.add("reveal"));

const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("visible");
        observer.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.12 }
);
revealTargets.forEach((el) => observer.observe(el));

// ---------- Formulaire -> WhatsApp ----------
const NEED_LABELS = {
  ecom: "E-commerce COD — je dépense déjà en pub",
  local: "Commerce local — je veux être trouvé",
  start: "Je démarre — je ne sais pas par où commencer",
  agency: "J'ai déjà une agence — je veux un audit",
};

function openWhatsApp(message) {
  const url = `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(message)}`;
  window.open(url, "_blank", "noopener");
}

const form = document.getElementById("auditForm");

form.addEventListener("submit", (event) => {
  event.preventDefault();
  if (!form.reportValidity()) return;

  const fields = form.elements;
  const name = fields.namedItem("name").value.trim();
  const phone = fields.namedItem("phone").value.trim();
  const need = NEED_LABELS[fields.namedItem("need").value] || fields.namedItem("need").value;

  const message = [
    "Bonjour, je demande un Audit 360.",
    `Nom : ${name}`,
    `Téléphone : ${phone}`,
    `Situation : ${need}`,
  ].join("\n");

  openWhatsApp(message);

  let status = form.querySelector(".form-status");
  if (!status) {
    status = document.createElement("p");
    status.className = "form-status";
    form.appendChild(status);
  }
  status.textContent = "WhatsApp s'ouvre avec votre demande. Réponse en moins de 4 h ouvrées.";
});

// ---------- Lien WhatsApp du footer ----------
document.getElementById("footerWhatsapp").addEventListener("click", (event) => {
  event.preventDefault();
  openWhatsApp("Bonjour, je viens du site Cheap Boost.");
});

// ---------- Année ----------
document.getElementById("year").textContent = new Date().getFullYear();
