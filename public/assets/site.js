"use strict";

const menu = document.querySelector(".mobile-menu");
const menuSummary = menu.querySelector("summary");

function closeMenu(returnFocus = false) {
  menu.open = false;
  if (returnFocus) menuSummary.focus();
}

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && menu.open) closeMenu(true);
});
document.addEventListener("click", (event) => {
  if (menu.open && !menu.contains(event.target)) closeMenu();
});
menu.addEventListener("click", (event) => {
  if (event.target.closest("a")) closeMenu();
});
matchMedia("(max-width:900px)").addEventListener("change", () => closeMenu());

const form = document.querySelector("#rfq");
if (form) {
  const result = document.querySelector("#rfq-result");
  const fallback = document.querySelector("#rfq-fallback");
  const capability = form.elements.namedItem("capability");
  const query = new URLSearchParams(location.search);
  const requestedCapability = query.get("capability");
  const product = form.elements.namedItem("product");
  product.value = (query.get("product") || "").slice(0, product.maxLength);
  if (
    Array.from(capability.options).some(
      (option) => option.value === requestedCapability,
    )
  ) {
    capability.value = requestedCapability;
  }

  const labels = {
    name: "Full name",
    company: "Company",
    email: "Business email",
    phone: "Phone",
    country: "Country",
    product: "Component",
    quantity: "Quantity",
    capability: "Capability",
    requirements: "Requirements",
    material: "Material",
    delivery: "Required delivery date",
    specs: "Specifications",
  };

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    for (const field of form.querySelectorAll(
      "input[required], textarea[required]",
    )) {
      if (!field.value.trim()) {
        field.setCustomValidity("Enter a value for this field.");
        field.reportValidity();
        return;
      }
    }
    const lines = [];
    for (const [key, value] of new FormData(form)) {
      const text = value.trim();
      if (text && labels[key]) lines.push(labels[key] + ": " + text);
    }
    const message = ["ASES quotation inquiry", ...lines].join("\n");
    const destination = new URL(form.dataset.whatsapp);
    destination.searchParams.set("text", message);
    const link = document.createElement("a");
    link.className = "button outline";
    link.href = destination;
    link.textContent = "Open WhatsApp";
    const note = document.createElement("p");
    note.textContent =
      "Your inquiry is prepared, not sent. Review it in WhatsApp before sending. Avoid confidential drawings or sensitive specifications.";
    result.replaceChildren(note, link);
  });
  form.addEventListener("input", (event) => {
    event.target.setCustomValidity?.("");
    result.replaceChildren();
  });
  fallback.hidden = true;
  form.hidden = false;
}
