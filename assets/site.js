/* Highlight report navigation without changing the document's anchor behavior. */
const links = [...document.querySelectorAll(".sidebar nav a")];
const sections = links.map(link => document.querySelector(link.getAttribute("href"))).filter(Boolean);
function updateSection() {
  const current = sections.filter(section => section.getBoundingClientRect().top <= 120).at(-1);
  links.forEach(link => {
    const active = current && link.hash === "#" + current.id;
    link.classList.toggle("active", Boolean(active));
    if (active) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  });
}
let pending = false;
window.addEventListener("scroll", () => {
  if (pending) return;
  pending = true;
  requestAnimationFrame(() => { updateSection(); pending = false; });
}, {passive: true});
updateSection();
